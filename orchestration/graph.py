"""LangGraph assembly."""

from __future__ import annotations

from langgraph.graph import StateGraph, END

from orchestration.state import AgentState
from orchestration.supervisor import decide
from orchestration.specialists import eudr_compliance, supplier_match, logistics, pricing
from agents.approval import reverify_approved

SPECIALISTS = {
    "eudr_compliance": eudr_compliance.handle,
    "supplier_match": supplier_match.handle,
    "logistics": logistics.handle,
    "pricing": pricing.handle,
}


def supervisor_node(state: AgentState) -> AgentState:
    state["next_agent"] = decide(state.get("user_input", ""))
    return state


def specialist_node(state: AgentState) -> AgentState:
    action = state.get("pending_action")
    if action and not reverify_approved(action, bool(state.get("approved", False))):
        raise PermissionError(f"approval required for action: {action}")
    fn = SPECIALISTS.get(state.get("next_agent", "eudr_compliance"), eudr_compliance.handle)
    state["answer"] = fn(state.get("user_input", ""), state.get("user_id", ""))
    return state


def approval_gate(state: AgentState) -> AgentState:
    # Re-verify approval in code at execution time.
    if state.get("requires_approval") and not state.get("approved", False):
        raise PermissionError("human approval required and not granted")
    state["approved"] = True if not state.get("requires_approval") else bool(state.get("approved", False))
    return state


def build_graph(checkpointer=None, hitl: bool = False):
    g = StateGraph(AgentState)
    g.add_node("supervisor", supervisor_node)
    g.add_node("approval_gate", approval_gate)
    g.add_node("specialist", specialist_node)
    g.set_entry_point("supervisor")
    g.add_edge("supervisor", "approval_gate")
    g.add_edge("approval_gate", "specialist")
    g.add_edge("specialist", END)
    # HITL: interrupt_before=["approval_gate"] when write actions are pending.
    interrupt_before = ["approval_gate"] if hitl else None
    return g.compile(checkpointer=checkpointer, interrupt_before=interrupt_before)
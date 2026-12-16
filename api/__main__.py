"""API entry point."""

from orchestration.aio import run_async


def main() -> None:
    from api.main import app

    run_async(_serve(app))


async def _serve(app) -> None:  # pragma: no cover
    import uvicorn

    config = uvicorn.Config(app, host="127.0.0.1", port=8000, log_level="info")
    server = uvicorn.Server(config)
    await server.serve()


if __name__ == "__main__":
    main()

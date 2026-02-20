"""Application entry point."""
from src.configs.dispatcher import create_app

app = create_app()

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("manage:app", host="0.0.0.0", port=8000, reload=True)


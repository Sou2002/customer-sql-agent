import uvicorn
from fastapi import FastAPI

from src.api.routes import chat_router


app = FastAPI(
    title="Customer SQL Agent"
)

app.include_router(chat_router)


if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)
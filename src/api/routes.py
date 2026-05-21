from fastapi import APIRouter
from langchain_core.messages import HumanMessage

from src.sql_agent.graph import agent
from src.utils.logger import get_logger
from src.api.models import InputModel, OutputModel

chat_router = APIRouter()
logger = get_logger(__name__)

@chat_router.post("/chat")
def chat(request: InputModel) -> OutputModel:
    logger.info(f"Request received: {request}")
    results = agent.invoke({
        "messages": [HumanMessage(content=request.message)]
    })
    return OutputModel(
        response=results["messages"][-1].content
    )
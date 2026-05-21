from typing import Literal

from langgraph.graph import END
from langchain_core.messages import SystemMessage, ToolMessage
from langchain.agents import AgentState

from src.sql_agent.prompts import SYSTEM_PROMPT
from src.sql_agent.tools import all_tools_by_name
from src.sql_agent.chat_model_service import chat_model


def llm_call(state: AgentState) -> AgentState:
    return {
        "messages": [
            chat_model.invoke(
                [SystemMessage(content=SYSTEM_PROMPT)]
                + state["messages"]
            )
        ]
    }


def tool_node(state: AgentState) -> AgentState:
    result = []
    for tool_call in state["messages"][-1].tool_calls:
        tool = all_tools_by_name[tool_call["name"]]
        observation = tool.invoke(tool_call["args"])
        result.append(ToolMessage(
            content=str(observation),
            tool_call_id=tool_call["id"]
        ))
    return {"messages": result}


def should_continue(state: AgentState) -> Literal["tool_node", END]:
    last_message = state["messages"][-1]
    if last_message.tool_calls:
        return "tool_node"
    return END
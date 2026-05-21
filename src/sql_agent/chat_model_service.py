from langchain_groq import ChatGroq

from src.utils.secrets import GROQ_API_KEY
from src.sql_agent.tools import all_tools


chat_model = ChatGroq(
    model="openai/gpt-oss-20b",
    api_key=GROQ_API_KEY
).bind_tools(
    all_tools
)
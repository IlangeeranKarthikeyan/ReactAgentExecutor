from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

load_dotenv()

@tool
def triple(num:float) -> float:
    """
    param num: a number to be tripled
    returns: the triple of the given input number
    """
    return float(num) * 3

tools = [TavilySearch(max_result=1), triple]

llm = ChatOpenAI(model="gpt-6.2-sol").bind_tools(tools)
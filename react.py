from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

load_dotenv()

@tool
def triple(number: float) -> float:
  """
    Parse number: a number to triple 
  """
  return float(number) * 3

tools = [TavilySearch(max_results=1), triple]

llm = ChatOpenAI(model="gpt-5.4-mini", temperature=0).bind_tools(tools)


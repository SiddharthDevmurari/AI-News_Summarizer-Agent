# from langchain_core.tools import tool
# from langchain_tavily import TavilySearch  # <-- FIXED: TavilySearchResults is now TavilySearch
# from langgraph.prebuilt import ToolNode
# from pydantic import BaseModel, Field

# # 1. Define a strict Pydantic schema for the tool
# class SearchInput(BaseModel):
#     query: str = Field(description="The exact search query string to look up.")

# # 2. Bind the schema directly to the tool decorator
# @tool("search_web", args_schema=SearchInput)
# def search_web(query: str):
#     """Search the web for real-time information, ratings, and facts."""
#     # Initialize the correct class from the langchain_tavily package
#     tavily_tool = TavilySearch(max_results=5)
#     return tavily_tool.invoke({"query": query})

# def get_web_tools():
#     tools = [search_web]
#     return tools 

# def create_web_tool_node(tools):
#     """Create and return a tool node for the graph."""
#     tool_node = ToolNode(tools)
#     return tool_node

from langchain_community.tools.tavily_search import TavilySearchResults
from langgraph.prebuilt import ToolNode

def get_web_tools():
    # The community version has a strict, simple schema natively.
    # It only accepts 'query', preventing Llama from making mistakes!
    websearch_tool = TavilySearchResults(max_results=5)
    
    tools = [websearch_tool]
    return tools 

def create_web_tool_node(tools):
    """Create and return a tool node for the graph."""
    tool_node = ToolNode(tools)
    return tool_node
from typing import TypedDict, Annotated
from langgraph.graph.message import add_messages
from langchain_core.messages import AnyMessage

# Added total=False so LangGraph doesn't crash if keys are missing at startup
class NewsState(TypedDict, total=False):
    # Tracks the chat history using a reducer to append messages
    messages: Annotated[list[AnyMessage], add_messages] 
    
    # Stores the user's selected time frame (e.g., "Daily", "Weekly", "Monthly")
    time_frame: str 
    
    # Stores the raw news string fetched from DuckDuckGo
    news_data: str
    
    # Stores the generated markdown summary
    summary: str
    
    # Stores the path of the saved summary file
    filename: str
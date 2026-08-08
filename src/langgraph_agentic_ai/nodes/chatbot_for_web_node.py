from langchain_core.messages import SystemMessage
from src.langgraph_agentic_ai.state.state import State
from src.langgraph_agentic_ai.tools.WebSearch_tool import get_web_tools 

class Chatbotnode_web:
    def __init__(self, llm):
        self.llm = llm 

    def response(self, state: State) -> dict:
        tools = get_web_tools()
        llm_with_tools = self.llm.bind_tools(tools)

        # Updated guardrail prompt to prevent XML hallucinations
        system_prompt = SystemMessage(
            content=(
                "You are a helpful assistant with access to web search tools. "
                "CRITICAL RULE 1: Do NOT use tools for simple greetings (e.g., 'hi', 'hello', 'hey'), "
                "casual conversation, or basic common knowledge. "
                "CRITICAL RULE 2: When you need to call a tool, you MUST use the native JSON tool-calling API. "
                "NEVER output raw XML or tags like <function=search_web>. Just call the tool natively."
            )
        )

        messages = [system_prompt] + state["messages"]

        response = llm_with_tools.invoke(messages)
        return {"messages": [response]}
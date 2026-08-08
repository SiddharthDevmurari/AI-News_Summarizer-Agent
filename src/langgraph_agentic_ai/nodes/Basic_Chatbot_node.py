from src.langgraph_agentic_ai.state.state import State

class BasicChatbotNode:
    def __init__(self , llm):
        self.llm = llm 

    def response(self , state:State) -> dict:

        return {"messages":self.llm.invoke(state['messages'])}

    


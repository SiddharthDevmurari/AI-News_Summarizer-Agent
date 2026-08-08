import streamlit as st 
from langgraph.graph import StateGraph, START, END
from src.langgraph_agentic_ai.state.state import State
from src.langgraph_agentic_ai.state.news_state import NewsState
from src.langgraph_agentic_ai.nodes.Basic_Chatbot_node import BasicChatbotNode
from src.langgraph_agentic_ai.tools.WebSearch_tool import get_web_tools, create_web_tool_node
from langgraph.prebuilt import tools_condition
from src.langgraph_agentic_ai.nodes.chatbot_for_web_node import Chatbotnode_web
from src.langgraph_agentic_ai.nodes.news_nodes import AINewsNode

class GraphBuilder:
    def __init__(self, llm):
        self.llm = llm

    def basic_chatbot_build_graph(self):
        self.graph_builder = StateGraph(State)
        self.basic_chatbot_node = BasicChatbotNode(self.llm)

        self.graph_builder.add_node("Chatbot", self.basic_chatbot_node.response)
        self.graph_builder.add_edge(START, "Chatbot")
        self.graph_builder.add_edge("Chatbot", END)

    def chatbot_tools_build_graph(self):
        self.graph_builder = StateGraph(State)
        tools = get_web_tools()
        tool_node = create_web_tool_node(tools=tools)

        self.chatbot_with_web = Chatbotnode_web(self.llm)

        self.graph_builder.add_node("chatbot", self.chatbot_with_web.response)
        self.graph_builder.add_node("tools", tool_node)

        self.graph_builder.add_edge(START, "chatbot")
        self.graph_builder.add_conditional_edges("chatbot", tools_condition)
        self.graph_builder.add_edge("tools", "chatbot")

    def ai_news_build_graph(self):
        # Crucial: This must use NewsState, not the default State!
        self.graph_builder = StateGraph(NewsState)
        self.news_nodes = AINewsNode(self.llm)

        # Add Nodes
        self.graph_builder.add_node("fetch_news", self.news_nodes.fetch_news)
        self.graph_builder.add_node("summarize", self.news_nodes.summarize_news)
        self.graph_builder.add_node("save_result", self.news_nodes.save_result)

        # Draw the graph connections
        self.graph_builder.set_entry_point("fetch_news")
        self.graph_builder.add_edge("fetch_news", "summarize")
        self.graph_builder.add_edge("summarize", "save_result")
        self.graph_builder.add_edge("save_result", END)

    def setup_graph(self, usecase: str):
        # THIS is where it routes to your news graph. If this is missing, the graph is empty!
        if usecase == "Basic Chatbot":
            self.basic_chatbot_build_graph()
        elif usecase == "Chatbot with WebSearch":
            self.chatbot_tools_build_graph()
        elif usecase == "AI news":
            self.ai_news_build_graph()
            
        return self.graph_builder.compile()
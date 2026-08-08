import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage
import os

class DisplayResultStreamlit:
    def __init__(self, usecase, graph, user_message=None):
        self.usecase = usecase
        self.graph = graph
        self.user_message = user_message 

    def display_result_on_ui(self):
        usecase = self.usecase
        graph = self.graph
        user_message = self.user_message

        # ==========================
        # 1. Basic Chatbot
        # ==========================
        if usecase == "Basic Chatbot":
            for event in graph.stream({'messages': ("user", user_message)}):
                for value in event.values():
                    with st.chat_message("user"):
                        st.write(user_message)
                    with st.chat_message("assistant"):
                        st.write(value["messages"].content)  

        # ==========================
        # 2. Chatbot with WebSearch
        # ==========================
        elif usecase == "Chatbot with WebSearch":
            response = graph.invoke({"messages": [user_message]})
            for i in response["messages"]:
                if isinstance(i, HumanMessage):
                    with st.chat_message("user"):
                        st.write(i.content)
                elif isinstance(i, ToolMessage):
                    with st.chat_message("ai"):
                        st.write("🛠️ **Tool Output:**")
                        st.write(i.content)
                elif isinstance(i, AIMessage) and i.content:
                    with st.chat_message("assistant"):
                        st.write(i.content)
        # ==========================
        # 3. AI News Explorer
        # ==========================
        elif usecase == "AI news":
            time_frame = st.session_state.get("time_frame", "Daily")

            with st.spinner(f"Fetching and summarizing {time_frame} AI news..."):
                
                # Safely initialize ALL keys to prevent LangGraph validation crashes
                initial_state = {
                    "time_frame": time_frame,
                    "messages": [],
                    "news_data": "",
                    "summary": "",
                    "filename": ""
                }
                
                try:
                    # Invoke the graph with the full initial state
                    response = graph.invoke(initial_state)
                except Exception as e:
                    st.error(f"🚨 Backend Graph Error: {e}")
                    return

                # Safely check if the graph returned a valid dictionary
                if not response:
                    st.error("Error: The graph execution failed and returned no data. Check terminal for LangGraph errors.")
                    return

                summary = response.get("summary", "No summary generated.")
                filename = response.get("filename", "")

                # Render the generated Markdown Summary
                st.subheader(f"📰 {time_frame.capitalize()} AI News Summary")
                st.markdown(summary)

                # Show file save confirmation and download button
                if filename and os.path.exists(filename):
                    st.success(f"✅ Summary saved to `{filename}`")
                    
                    with open(filename, "r", encoding="utf-8") as f:
                        file_data = f.read()

                    st.download_button(
                        label="📥 Download Markdown Summary",
                        data=file_data,
                        file_name=os.path.basename(filename),
                        mime="text/markdown"
                    )
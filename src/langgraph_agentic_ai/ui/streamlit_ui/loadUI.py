import streamlit as st
import os

from src.langgraph_agentic_ai.ui.streamlit_ui.uiconfigfile import Config


class LoadStreamlitUi:
    def __init__(self):
        self.config = Config()
        self.user_controls = {}

    def load_streamlit_ui(self):
        # ==========================
        # Page Configuration
        # ==========================
        st.set_page_config(
            page_title=self.config.get_page_title(),
            page_icon="🤖",
            layout="wide",
            initial_sidebar_state="expanded"
        )

        # ==========================
        # Main Page
        # ==========================
        st.title("🤖 LangGraph Agentic AI")
        st.caption("Powered by LangGraph + LangChain + Groq + Gemini")

        # ==========================
        # Sidebar
        # ==========================
        with st.sidebar:

            st.header("⚙️ Configuration")
            st.caption("Configure your AI assistant")

            st.divider()

            # --------------------------
            # LLM Provider
            # --------------------------
            st.subheader("LLM Provider")

            self.user_controls["selected_llm"] = st.selectbox(
                "Select Provider",
                self.config.get_llm_options()
            )

            # --------------------------
            # Groq Configuration
            # --------------------------
            if self.user_controls["selected_llm"] == "groq":

                self.user_controls["selected_groq_model"] = st.selectbox(
                    "Select Model",
                    self.config.get_groq_model_options()
                )

                st.divider()

                st.subheader("API Configuration")

                # Saves the key to the dictionary AND Streamlit's session state 
                self.user_controls["GROQ_API_KEY"] = st.session_state["GROQ_API_KEY"] = st.text_input(
                    "Groq API Key",
                    type="password"
                )

                if not self.user_controls["GROQ_API_KEY"]:
                    st.warning("Please enter your Groq API Key.")

            st.divider()

            # --------------------------
            # Agent Use Case
            # --------------------------
            st.subheader("Agent")

            self.user_controls["selected_usecase"] = st.selectbox(
                "Use Case",
                self.config.get_usecase_options()
            )

            if self.user_controls["selected_usecase"] == "Chatbot with WebSearch":
                os.environ["TAVILY_API_KEY"] = self.user_controls["TAVILY_API_KEY"] = st.session_state["TAVILY_API_KEY"] = st.text_input(
                    "TAVILY_API_KEY",
                    type="password"
                )

                if not self.user_controls["TAVILY_API_KEY"]:
                    st.warning("Please enter your TAVILY_API_KEY.")

            if self.user_controls["selected_usecase"] == "AI news":

                st.subheader(" AI News Explorer ")

                timeframe = st.selectbox("Select the time frame" , ["Daily" , "Weekly" , "Monthly"])
                self.user_controls["time_frame"] = timeframe

                if st.button("Fatch Latest AI news " , use_container_width=True):
                    st.session_state.IsFatchButtonClicked = True
                    st.session_state.time_frame = timeframe
                    
                 


            st.divider()

            # --------------------------
            # Start Button
            # --------------------------
            if st.button("🚀 Start Chat", use_container_width=True):
                st.success("Configuration Loaded Successfully!")

        return self.user_controls
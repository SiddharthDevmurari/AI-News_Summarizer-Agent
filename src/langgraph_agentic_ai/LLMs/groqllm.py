import os
import streamlit as st
from langchain_groq import ChatGroq

class GroqLLM:
    def __init__(self, user_controls):
        self.user_controls = user_controls

    def get_groq_llm_model(self):
        try:
           
            groq_api_key = self.user_controls.get("GROQ_API_KEY", "")
            selected_groq_model = self.user_controls.get("selected_groq_model")
            env_api_key = os.getenv("GROQ_API_KEY", "")
            final_api_key = groq_api_key if groq_api_key else env_api_key

            
            if not final_api_key:
                st.error("Please Enter the Groq API KEY")
                st.stop() 
            if not selected_groq_model:
                st.error("Please select a Groq model.")
                st.stop()
            llm = ChatGroq(api_key=final_api_key, model=selected_groq_model , temperature=0)
            return llm
            
        except Exception as e:
           
            raise ValueError(f"Error Occurred With Exception: {e}") from e
        
        
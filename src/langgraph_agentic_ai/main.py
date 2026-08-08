# import streamlit as st
# from src.langgraph_agentic_ai.ui.streamlit_ui.loadUI import LoadStreamlitUi
# from src.langgraph_agentic_ai.LLMs.groqllm import GroqLLM
# from src.langgraph_agentic_ai.graph.graph_builder import GraphBuilder
# from src.langgraph_agentic_ai.ui.streamlit_ui.display_result import DisplayResultStreamlit


# def load_langgraph_agentic_ai_app():
#     """
#     Load and run the LangGraph Agentic AI Streamlit application.

#     This function initializes the Streamlit user interface, collects and
#     validates user configuration, configures the selected LLM and model,
#     builds the appropriate LangGraph workflow based on the chosen use case,
#     executes the application, and displays the generated results. It also
#     includes exception handling to ensure robust and user-friendly execution.

#     Returns:
#         None
#     """

#     ## Load UI 
#     ui = LoadStreamlitUi()
#     user_controls = ui.load_streamlit_ui()

#     if not user_controls :
#         st.error("Error : failed to load the user_input from the UI")
#         return

#     user_message = st.chat_input("Ask anything...")

#     if user_message : 
#         try:
#             ### lets make the OBJ of Groqllm so we can get the llm
#             obj_groqllm = GroqLLM(user_controls = user_controls)
#             llm = obj_groqllm.get_groq_llm_model()

#             if not llm:
#                 st.error("Error: LLM model could not be initialized")
#                 return
        
#             ### lets import the usecase from the loadUI.py file 
#             usecase = user_controls.get("selected_usecase")

#             if not usecase:
#                 st.error("Error: No use case selected.")
#                 return

#             ### Lets build the graph
#             Graph_builder = GraphBuilder(llm) 
#             try:
#                 graph = Graph_builder.setup_graph(usecase)
#                 DisplayResultStreamlit(usecase=usecase ,graph=graph , user_message=user_message).display_result_on_ui()
                
#             except Exception as e:
#                     st.error(f"Error : graph setup failed : {e}")


#         except Exception as e:
#              st.error(f"Error: Graph set up failed- {e}")
#              return 



import streamlit as st
from src.langgraph_agentic_ai.ui.streamlit_ui.loadUI import LoadStreamlitUi
from src.langgraph_agentic_ai.LLMs.groqllm import GroqLLM
from src.langgraph_agentic_ai.graph.graph_builder import GraphBuilder
from src.langgraph_agentic_ai.ui.streamlit_ui.display_result import DisplayResultStreamlit


def load_langgraph_agentic_ai_app():
    """
    Load and run the LangGraph Agentic AI Streamlit application.

    This function initializes the Streamlit user interface, collects and
    validates user configuration, configures the selected LLM and model,
    builds the appropriate LangGraph workflow based on the chosen use case,
    executes the application, and displays the generated results. It also
    includes exception handling to ensure robust and user-friendly execution.

    Returns:
        None
    """
    ui = LoadStreamlitUi()
    user_controls = ui.load_streamlit_ui()

    if not user_controls:
        st.error("Error: Failed to load user controls from UI.")
        return

    usecase = user_controls.get("selected_usecase")
    user_message = st.chat_input("Ask anything...")

    # Trigger execution if chat message is sent OR if AI news button was clicked
    is_news_fetch_clicked = st.session_state.get("IsFatchButtonClicked", False)

    if user_message or (usecase == "AI news" and is_news_fetch_clicked):
        try:
            obj_groqllm = GroqLLM(user_controls=user_controls)
            llm = obj_groqllm.get_groq_llm_model()

            if not llm:
                st.error("Error: LLM model could not be initialized.")
                return

            if not usecase:
                st.error("Error: No use case selected.")
                return

            graph_builder = GraphBuilder(llm)
            
            try:
                graph = graph_builder.setup_graph(usecase)
                
                # Execute and display result
                DisplayResultStreamlit(
                    usecase=usecase, 
                    graph=graph, 
                    user_message=user_message
                ).display_result_on_ui()

                # Reset button state after execution
                if is_news_fetch_clicked:
                    st.session_state.IsFatchButtonClicked = False

            except Exception as e:
                st.error(f"Error: Graph execution failed - {e}")

        except Exception as e:
            st.error(f"Error: Application initialization failed - {e}")


    


    
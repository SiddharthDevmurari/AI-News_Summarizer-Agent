import os
from langchain_community.utilities import DuckDuckGoSearchAPIWrapper
from langchain_community.tools import DuckDuckGoSearchResults
from langchain_core.prompts import ChatPromptTemplate
from src.langgraph_agentic_ai.state.news_state import NewsState

class AINewsNode:
    def __init__(self, llm):
        self.llm = llm

    def fetch_news(self, state: NewsState) -> dict:
        time_frame = state.get("time_frame", "Daily")

        def get_timeframe(tf):
            if tf == "Daily": return "d"
            elif tf == "Weekly": return "w"
            elif tf == "Monthly": return "m"
            return "d"

        try:
            wrapper = DuckDuckGoSearchAPIWrapper(
                time=get_timeframe(time_frame),
                max_results=5
            )
            news_tool = DuckDuckGoSearchResults(api_wrapper=wrapper)
            query = "Top Artificial Intelligence (AI) technology news India and globally"
            news_results = news_tool.invoke(query)
            
            if not news_results:
                news_results = "No recent AI news articles were found by DuckDuckGo."

        except Exception as e:
            # If DuckDuckGo blocks us, we capture the error
            news_results = f"Search Failed. Error: {e}"

        return {"news_data": news_results}

    def summarize_news(self, state: NewsState) -> dict:
        news_text = state.get("news_data", "No news data available.")

        prompt_template = ChatPromptTemplate.from_messages([
            ("system", """Summarize AI news articles into markdown format. For each item include:
            - Date in **YYYY-MM-DD** format in IST timezone
            - Concise sentences summary from latest news
            - Sort news by date wise (latest first)
            - Source URL as link
            Use format:
            ### [Date]
            - [Summary](URL)"""),
            ("user", "Articles:\n{articles}")
        ])

        try:
            formatted_prompt = prompt_template.format(articles=news_text)
            response = self.llm.invoke(formatted_prompt)
            summary_content = response.content
        except Exception as e:
            # If Groq fails (like a bad API key), we capture the error
            summary_content = f"LLM Generation Failed. Error: {e}"

        return {"summary": summary_content}

    def save_result(self, state: NewsState) -> dict:
        frequency = state.get("time_frame", "Daily")
        summary = state.get("summary", "No summary generated.")

        output_dir = "./AINews"
        os.makedirs(output_dir, exist_ok=True)

        filename = f"{output_dir}/{frequency}_summary.md"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"# {frequency.capitalize()} AI News Summary\n\n")
            f.write(summary)

        return {"filename": filename}
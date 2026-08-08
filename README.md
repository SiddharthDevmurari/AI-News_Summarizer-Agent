# 🤖 LangGraph Agentic AI - AI News Summarizer & Chatbot

An advanced, modular AI assistant application built using **LangGraph**, **LangChain**, and **Groq's** high-speed LLMs. This project features a state-driven architecture for managing conversational chatbots, real-time web search agents, and an automated **AI News Summarization** pipeline, all wrapped in a clean and interactive **Streamlit** web interface.

## ✨ Features

* **AI News Summarizer Pipeline:** Automatically fetches the latest AI news using the DuckDuckGo Search API and generates structured summaries using an LLM.
* **Multiple Timeframes:** Supports AI news summarization for **Daily, Weekly, and Monthly** periods.
* **Stateful Workflows:** Uses LangGraph `StateGraph` with structured `TypedDict` state management to pass information reliably between graph nodes.
* **Real-Time Web Search:** Integrates the Tavily Search API for retrieving up-to-date information from the web.
* **Smart Agentic Routing:** The chatbot can determine when web search is required and when it can answer using the LLM's internal knowledge.
* **High-Performance LLMs:** Powered by Groq's low-latency inference engine with support for models such as Llama 3.3.
* **Interactive Streamlit UI:** Provides a configurable sidebar for selecting the use case, entering API keys, selecting news timeframes, and interacting with the chatbot.
* **Downloadable AI News Reports:** Generated AI news summaries are saved as Markdown files and can be downloaded directly from the Streamlit interface.
* **Modular Architecture:** Separates graph construction, state management, nodes, tools, LLM initialization, and UI components for easier development and maintenance.

## 📂 Project Structure

```text
AI News Summarization/
├── AINews/                              # Auto-generated AI news summary files
├── app.py                               # Main Streamlit application entry point
├── requirements.txt                     # Python dependencies
└── src/
    └── langgraph_agentic_ai/
        ├── main.py                      # Main application controller
        │
        ├── graph/
        │   └── graph_builder.py         # LangGraph StateGraph construction
        │
        ├── LLMs/
        │   └── groqllm.py               # Groq LLM initialization
        │
        ├── nodes/
        │   ├── Basic_Chatbot_node.py    # Basic conversational chatbot node
        │   ├── chatbot_for_web_node.py  # Web-search enabled chatbot node
        │   └── news_nodes.py             # AI news fetching and summarization nodes
        │
        ├── state/
        │   ├── state.py                 # Base message state schema
        │   └── news_state.py             # AI news pipeline state schema
        │
        ├── tools/
        │   └── WebSearch_tool.py        # Tavily web search integration
        │
        └── ui/
            └── streamlit_ui/
                ├── display_result.py     # Graph execution and result display
                ├── loadUI.py             # Streamlit UI and sidebar configuration
                ├── uiconfigfile.ini      # UI configuration settings
                └── uiconfigfile.py       # Configuration parser utility
```

## 🚀 Getting Started

### Prerequisites

* Python 3.11+
* A [Groq API Key](https://console.groq.com/keys) for LLM inference
* A [Tavily API Key](https://tavily.com/) for real-time web search

### Installation

**1. Clone the repository:**

```bash
git clone https://github.com/SiddharthDevmurari/Agentic-AI-SimpleChatBot.git
cd Agentic-AI-SimpleChatBot
```

**2. Create and activate a virtual environment:**

```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

**3. Install dependencies:**

```bash
pip install -r requirements.txt
```

Make sure the required packages such as `streamlit`, `langchain`, `langchain-groq`, `langgraph`, `langchain-community`, `duckduckgo-search`, and `tavily-python` are included in your `requirements.txt`.

**4. Configure API Keys:**

You can enter the API keys directly through the Streamlit sidebar.

Alternatively, create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

## 💻 Usage

Run the Streamlit application using:

```bash
streamlit run app.py
```

The application will launch in your default browser, typically at:

```text
http://localhost:8501
```

### 💬 Chatbot

From the Streamlit sidebar:

1. Select the **Groq** LLM provider.
2. Enter your **Groq API Key**.
3. Select the desired chatbot use case.
4. Enter your message.
5. The LangGraph workflow processes the request and generates the response.
6. For web-search-enabled conversations, the agent can use Tavily to retrieve real-time information.

### 📰 AI News Summarizer

To generate an AI news report:

1. Open the Streamlit sidebar.
2. Select the **AI News** use case.
3. Enter your **Groq API Key**.
4. Select the desired timeframe:

   * `Daily`
   * `Weekly`
   * `Monthly`
5. Click **Fetch Latest AI News**.
6. The LangGraph pipeline fetches relevant AI news.
7. The retrieved articles are processed and summarized using the LLM.
8. The generated report is saved as a Markdown file inside the `AINews/` directory.
9. Download the generated Markdown report directly from the Streamlit interface.

## 🔄 AI News Summarization Workflow

The AI News pipeline follows a state-driven LangGraph workflow:

```text
User
 │
 ▼
Select News Timeframe
 │
 ▼
Fetch Latest AI News
 │
 ▼
Process Retrieved Articles
 │
 ▼
LLM-Based Summarization
 │
 ▼
Generate Structured Markdown
 │
 ▼
Save Report to AINews/
 │
 ▼
Download / View Summary
```

This workflow demonstrates how LangGraph can be used to build a multi-step AI application where information is passed between specialized nodes using a shared state.

## 🧠 Agentic Web Search Workflow

The web-search chatbot uses an agentic workflow to determine whether a search tool is required:

```text
User Query
    │
    ▼
   LLM
    │
    ├── Normal Question ──────► Generate Response
    │
    └── Requires Current Data
                 │
                 ▼
          Tavily Web Search
                 │
                 ▼
          Search Results
                 │
                 ▼
               LLM
                 │
                 ▼
          Final Response
```

This allows the chatbot to combine the LLM's reasoning capabilities with real-time information retrieval.

## 🏗️ Architecture

The project follows a modular architecture:

* **State:** Defines the data structures shared between LangGraph nodes.
* **Nodes:** Contains individual processing units such as chatbot, web search, and news summarization nodes.
* **Graph:** Builds and compiles the LangGraph workflows.
* **Tools:** Contains external tool integrations such as Tavily Web Search.
* **LLMs:** Handles initialization and configuration of the Groq language model.
* **UI:** Contains Streamlit components, configuration management, and result rendering.
* **Main Controller:** Coordinates application execution based on the selected use case.

## 🛠️ Built With

* [LangGraph](https://python.langchain.com/) - For building stateful and multi-step AI workflows.
* [LangChain](https://python.langchain.com/) - For LLM integration, prompts, tools, and message structures.
* [Streamlit](https://streamlit.io/) - For building the interactive web interface.
* [Groq](https://groq.com/) - For high-speed LLM inference.
* [DuckDuckGo Search](https://pypi.org/project/duckduckgo-search/) - For retrieving AI news from the web.
* [Tavily](https://tavily.com/) - For AI-focused real-time web search.
* **Python** - Core programming language used for the project.

## 📚 Concepts Demonstrated

This project demonstrates practical implementation of:

* LangGraph `StateGraph`
* Graph nodes and edges
* `START` and `END` workflow execution
* Typed state management using `TypedDict`
* LLM integration with Groq
* Tool calling
* Agentic web search
* Conditional routing
* Multi-step AI workflows
* News retrieval and summarization
* Streamlit application development
* Modular Python project architecture
* Markdown report generation

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

Feel free to open an issue or submit a pull request to improve the project.

## 👨‍💻 Author

**Siddharth Devmurari**

* GitHub: [@SiddharthDevmurari](https://github.com/SiddharthDevmurari)

## 📝 License

This project is licensed under the **MIT License**.

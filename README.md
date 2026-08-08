# 🤖 LangGraph Agentic AI Chatbot with Websearch

A stateful, interactive AI assistant application built using **LangGraph**, **LangChain**, and **Groq's** high-speed LLMs. This project features a modular architecture to manage AI workflows and state, integrating a dynamic Web Search tool, all wrapped in a clean, user-friendly **Streamlit** web interface.

## ✨ Features

* **Stateful Workflows:** Built with LangGraph to maintain conversational context and manage complex agentic loops (`START` to `END`).
* **Real-Time Web Search:** Integrates the Tavily Search API, allowing the agent to autonomously fetch real-time facts, news, and data when needed.
* **Smart Routing (Agentic AI):** The LLM intelligently decides when to rely on its internal knowledge (for greetings/casual chat) and when to trigger the web search tool.
* **High-Performance LLMs:** Integrated with Groq for ultra-fast, low-latency AI responses (featuring models like Llama 3.3 and Mixtral).
* **Interactive UI:** A dynamic Streamlit interface allowing users to configure API keys, select models, and view tool execution status in real-time.
* **Modular Architecture:** Clean object-oriented separation of concerns between UI, Graph building, State management, Tools, and LLM initialization.

## 📂 Project Structure

```text
Agentic_AI_Projects/
├── .env                    # Environment variables (Ignored by Git)
├── .gitignore              # Git ignore rules
├── app.py                  # Main Streamlit application entry point
├── requirements.txt        # Python dependencies
└── src/
    └── langgraph_agentic_ai/
        ├── graph/          # LangGraph setup, node mapping, and edge routing
        ├── LLMs/           # Groq LLM initialization and configuration
        ├── nodes/          # Graph nodes (Basic Chatbot & Web Search Chatbot)
        ├── state/          # State management for LangGraph messages
        ├── tools/          # Web search tool wrappers (Tavily integration)
        └── ui/
            └── streamlit_ui/ # Streamlit components, config parsing, and chat display
```

## 🚀 Getting Started

### Prerequisites
* Python 3.11+
* A [Groq API Key](https://console.groq.com/keys) (For LLM Inference)
* A [Tavily API Key](https://tavily.com/) (For Web Search)

### Installation

**1. Clone the repository:**
```bash
git clone [https://github.com/SiddharthDevmurari/Agentic-AI-SimpleChatBot.git](https://github.com/SiddharthDevmurari/Agentic-AI-SimpleChatBot.git)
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
*(Make sure `langchain-groq`, `langchain-community`, `langgraph`, and `tavily-python` are included in your requirements).*

**4. Configure Environment Variables:**
Create a `.env` file in the root directory and add your API keys. You can also configure these directly through the Streamlit UI sidebar.
```env
GROQ_API_KEY=your_groq_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

### Usage

Run the Streamlit application using the following command:
```bash
streamlit run app.py
```
This will launch the application in your default web browser (typically at `http://localhost:8501`). From the sidebar:
1. Select your LLM Provider (Groq).
2. Choose a Model (e.g., `llama-3.3-70b-versatile`).
3. Select the Use Case (`Basic Chatbot` or `Chatbot with WebSearch`).
4. Start chatting!

## 🛠️ Built With

* [LangGraph](https://python.langchain.com/v0.1/docs/langgraph/) - For building stateful, multi-actor applications with LLMs.
* [LangChain](https://python.langchain.com/) - The underlying framework for tool binding and message structures.
* [Streamlit](https://streamlit.io/) - For the front-end user interface.
* [Groq](https://groq.com/) - The fast AI inference engine powering the LLM responses.
* [Tavily](https://tavily.com/) - The search engine optimized for AI agents.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! 
Feel free to check out the [issues page](https://github.com/SiddharthDevmurari/Agentic-AI-SimpleChatBot/issues).

## 👨‍💻 Author

**Siddharth Devmurari**
* GitHub: [@SiddharthDevmurari](https://github.com/SiddharthDevmurari)

## 📝 License

This project is licensed under the MIT License.
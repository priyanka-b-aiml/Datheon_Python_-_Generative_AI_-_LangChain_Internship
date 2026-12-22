# 🤖 Datheon Task 3 — Autonomous AI Agent

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=chainlink&logoColor=white" alt="LangChain" />
  <img src="https://img.shields.io/badge/Google_Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Google Gemini" />
  <img src="https://img.shields.io/badge/DuckDuckGo-FF5722?style=for-the-badge&logo=duckduckgo&logoColor=white" alt="DuckDuckGo" />
</p>

<p align="center">
  <strong>An AI-powered autonomous agent that selects tools, executes tasks, and combines results to answer user queries.</strong>
</p>

---

## 🌟 Project Overview

The **Autonomous AI Agent** is developed as part of Datheon Academy's Task 3. It uses Python, LangChain, and Google Gemini to understand user queries, select appropriate tools, and execute tasks autonomously.

The agent can search the web, perform calculations, and read local files. It can also combine multiple tools to answer compound queries in a single workflow.

## ✨ Key Features

- 🌐 **Web Search** — Retrieves online information using DuckDuckGo.
- 🧮 **Python Calculator** — Evaluates arithmetic expressions.
- 📄 **Local File Reader** — Reads project notes from a local text file.
- 🤖 **Autonomous Tool Selection** — Selects tools based on the user's request.
- 🔗 **Multi-Tool Execution** — Combines multiple tools to solve compound queries.
- 📋 **Action and Observation Logging** — Displays tool calls, inputs, observations, and final responses.
- 🔐 **Secure API Configuration** — Uses a securely configured Gemini API key.

## 🏗️ Agent Workflow

```text
             👤 User Query
                   |
                   v
          🤖 Google Gemini
                   |
                   v
           🔗 LangChain Agent
                   |
             Tool Selection
                   |
        +----------+----------+
        |          |          |
        v          v          v
    🌐 Web      🧮 Python   📄 Local File
     Search     Calculator     Reader
        |          |          |
        +----------+----------+
                   |
                   v
           📋 Observations
                   |
                   v
             💡 Final Answer
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | Agent creation and tool integration |
| Google Gemini | Language model and tool selection |
| DuckDuckGo (`ddgs`) | Web search |
| Kaggle Notebooks | Development and testing |

## 📂 Project Structure

```text
datheon-task3-autonomous-ai-agent/
│
├── datheon-task3-autonomous-ai-agent.ipynb
├── agent_notes.txt
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/priyanka-b-aiml/datheon-task3-autonomous-ai-agent.git
cd datheon-task3-autonomous-ai-agent
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the Gemini API key

Configure `GEMINI_API_KEY` using your environment's secret manager or an environment variable.

**Never hardcode or commit API keys to GitHub.**

### 4. Run the notebook

Open `datheon-task3-autonomous-ai-agent.ipynb` in Kaggle or a compatible Jupyter environment, configure the API key securely, and run the cells in order.

## 🧪 Sample Test Cases

| Task | Expected Result |
|---|---|
| Calculate 125 × 24 | `3000` |
| Read `agent_notes.txt` | Summary of the project tools |
| Search for the official Python website | `https://www.python.org/` |
| Execute a compound query | Uses all three tools and combines their results |

## 🎯 Learning Outcomes

- Understanding autonomous AI agents and tool calling.
- Integrating large language models with external tools.
- Implementing web search, calculator, and file-reading tools.
- Building multi-step AI workflows.
- Handling tool inputs, observations, and responses.
- Debugging agent execution and search results.
- Managing API credentials securely.

## 👩‍💻 Author

**Priyanka Balamurugan**

- GitHub: [@priyanka-b-aiml](https://github.com/priyanka-b-aiml)
- LinkedIn: [Priyanka Balamurugan](https://www.linkedin.com/in/priyanka-balamurugan-471915382/)

## 🏆 Program

**Datheon Academy — Task 3: Autonomous AI Agent**

---

<p align="center">
  <strong>Built with Python, LangChain, and Google Gemini 🚀</strong>
</p>

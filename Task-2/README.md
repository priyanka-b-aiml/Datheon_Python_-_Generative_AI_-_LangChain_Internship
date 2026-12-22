# 📚 Datheon Task 2 — RAG Document Q&A Assistant

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=chainlink&logoColor=white" alt="LangChain" />
  <img src="https://img.shields.io/badge/ChromaDB-6C47FF?style=for-the-badge&logoColor=white" alt="ChromaDB" />
  <img src="https://img.shields.io/badge/Google_Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Google Gemini" />
</p>

<p align="center">
  <strong>An AI-powered document question-answering system using Retrieval-Augmented Generation (RAG).</strong>
</p>

---

## 🌟 Project Overview

The **RAG Document Q&A Assistant** is developed as part of Datheon Academy's Task 2. It uses Python, LangChain, vector embeddings, ChromaDB, and Google Gemini to retrieve relevant information from documents and generate context-based answers.

Instead of relying only on the language model's general knowledge, the system retrieves relevant document sections and uses them as context to answer user questions.

## ✨ Key Features

- 📄 **Document Loading** — Loads text and PDF documents.
- ✂️ **Text Chunking** — Splits documents into smaller, manageable chunks using recursive text splitting.
- 🧠 **Text Embeddings** — Converts text chunks into numerical vector representations.
- 🗄️ **Vector Database** — Stores and searches document embeddings using ChromaDB.
- 🔍 **Semantic Retrieval** — Finds document sections relevant to a user's question.
- 💬 **Context-Grounded Answers** — Uses retrieved information to generate responses with Google Gemini.
- 🔗 **RAG Pipeline** — Connects document processing, retrieval, and answer generation into one workflow.

## 🏗️ System Workflow

```text
          📄 Input Documents
             PDF / TXT
                 |
                 v
        📥 Document Loading
                 |
                 v
          ✂️ Text Chunking
                 |
                 v
          🧠 Embeddings
                 |
                 v
           🗄️ ChromaDB
          Vector Storage
                 |
                 v
          ❓ User Question
                 |
                 v
          🔍 Relevant Search
                 |
                 v
        📚 Retrieved Context
                 |
                 v
          🤖 Google Gemini
                 |
                 v
          💬 Final Answer
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | Document processing and RAG pipeline |
| ChromaDB | Vector storage and similarity search |
| Hugging Face Embeddings | Text embedding generation |
| Sentence Transformers | Embedding model support |
| Google Gemini | Context-based answer generation |
| PyPDF | PDF document loading |
| Kaggle Notebooks | Development and testing |

## 📂 Project Structure

```text
datheon-task2-rag-document-qa/
│
├── datheon-task2-rag-document-qa.ipynb
├── ai_ml_notes.txt
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/priyanka-b-aiml/datheon-task2-rag-document-qa.git
cd datheon-task2-rag-document-qa
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the Gemini API key

Configure `GEMINI_API_KEY` securely through your notebook platform's secret manager or an environment variable.

**Never hardcode or upload API keys to GitHub.**

### 4. Run the notebook

Open `datheon-task2-rag-document-qa.ipynb` in Kaggle or a compatible Jupyter environment, configure the required secrets, and execute the cells in order.

## 🧪 Example Use Case

**Document:** AI and Machine Learning notes.

**User question:** What is machine learning?

**RAG pipeline:**
1. Searches the vector database for relevant document chunks.
2. Retrieves the most relevant context.
3. Passes the context and question to Google Gemini.
4. Generates an answer based on the retrieved information.

## 🎯 Learning Outcomes

- Understanding Retrieval-Augmented Generation (RAG).
- Loading and processing PDF and text documents.
- Implementing recursive text chunking.
- Generating vector embeddings.
- Using ChromaDB for semantic retrieval.
- Connecting retrieved context with a large language model.
- Building document-based question-answering applications.
- Managing API credentials securely.

## 👩‍💻 Author

**Priyanka Balamurugan**

- GitHub: [@priyanka-b-aiml](https://github.com/priyanka-b-aiml)
- LinkedIn: [Priyanka Balamurugan](https://www.linkedin.com/in/priyanka-balamurugan-471915382/)

## 🏆 Program

**Datheon Academy — Task 2: RAG Document Q&A**

---

<p align="center">
  <strong>Built with Python, LangChain, and Google Gemini 🚀</strong>
</p>

# 🤖 Datheon Task 4 — AI Chatbot with Streamlit & Google Gemini

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=chainlink&logoColor=white" alt="LangChain">
  <img src="https://img.shields.io/badge/Google_Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Google Gemini">
</p>

<p align="center">
  <b>An interactive AI chatbot powered by Google Gemini, LangChain, and Streamlit.</b>
</p>

<p align="center">
  🚀 <b>Live Demo:</b>
  <a href="https://datheon-task4-chatbot-4k7dqyx3rdol4upc32dcia.streamlit.app/">Try the Datheon AI Chatbot</a>
</p>

---

## 📌 Project Overview

The **Datheon AI Chatbot** is developed as part of Datheon Academy's Task 4. It uses Python, LangChain, Google Gemini, and Streamlit to create an interactive conversational AI application.

Users can enter questions, receive AI-generated responses, and continue conversations using previous messages as context.

The application supports streaming responses, allowing generated text to appear progressively in the chat interface.

## ✨ Key Features

- 💬 **Interactive Chat Interface** — Communicate with the AI through a browser-based interface.
- 🤖 **Google Gemini Integration** — Generate responses using a Gemini language model.
- 🔗 **LangChain Integration** — Connect the application to the language model and manage conversation messages.
- ⚡ **Streaming Responses** — Display generated text progressively.
- 🧠 **Conversation Context** — Use previous messages for follow-up questions during the active session.
- 🎨 **Streamlit Web Interface** — Provide a simple and interactive chatbot experience.
- 🔐 **Secure API Configuration** — Load the Gemini API key from environment variables or Streamlit Secrets.
- 🗂️ **Session-Based Chat History** — Maintain conversation messages during the active session.
- ☁️ **Cloud Deployment** — Access the chatbot online through Streamlit Community Cloud.

## 🏗️ Chatbot Workflow

```text
              👤 User
                 |
                 v
          💬 Enter Message
                 |
                 v
          🎨 Streamlit UI
                 |
                 v
        🔗 LangChain Messages
                 |
                 v
          🤖 Google Gemini
                 |
                 v
        ⚡ Stream Response
                 |
                 v
       💡 Display AI Response
                 |
                 v
       🧠 Update Chat History
                 |
                 v
        👤 Follow-up Question
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive chatbot web interface |
| LangChain | LLM integration and conversation management |
| Google Gemini API | AI-powered response generation |
| `langchain-google-genai` | Connects LangChain with Google Gemini |
| `python-dotenv` | Loads local environment variables |
| Git & GitHub | Version control and source code hosting |
| Streamlit Community Cloud | Online application deployment |

## 📂 Project Structure

```text
datheon-task4-chatbot/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

**Note:** The `.env` file and `.venv/` directory are kept locally and excluded from GitHub.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/priyanka-b-aiml/datheon-task4-chatbot.git
cd datheon-task4-chatbot
```

### 2. Create a virtual environment

```bash
py -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the project directory and add your API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Get an API key through [Google AI Studio](https://aistudio.google.com/).

**Security reminder:** Never hardcode or commit API keys to GitHub. For Streamlit Community Cloud, configure the key in the app's Secrets settings.

### 5. Run the chatbot

```bash
py -m streamlit run app.py
```

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

The chatbot is now ready to use locally! 🚀

## ☁️ Live Deployment

The application is deployed using Streamlit Community Cloud.

**Try it online:**  
https://datheon-task4-chatbot-4k7dqyx3rdol4upc32dcia.streamlit.app/

The live application uses a securely configured Gemini API key through Streamlit Secrets.

## 🧪 Sample Interaction

| Input | Expected Behaviour |
|---|---|
| Hello! | Generates a conversational response. |
| Explain Artificial Intelligence. | Provides an AI-generated explanation. |
| What is Machine Learning? | Generates an explanation of Machine Learning. |
| Explain it with an example. | Uses previous conversation context when available. |
| Write a Python program to add two numbers. | Generates a relevant code example. |

*Actual responses depend on the prompt, configured model, and API availability.*

## 🎯 Learning Outcomes

- Understanding Large Language Models (LLMs) and Generative AI.
- Integrating Google Gemini with LangChain.
- Developing interactive web applications using Streamlit.
- Implementing streaming AI responses.
- Managing conversation history and contextual messages.
- Configuring API credentials securely using environment variables and Streamlit Secrets.
- Organizing and documenting a Python AI application.
- Publishing source code using GitHub.
- Deploying an AI application using Streamlit Community Cloud.

## 👩‍💻 Author

**Priyanka Balamurugan**

- **GitHub:** [@priyanka-b-aiml](https://github.com/priyanka-b-aiml)
- **LinkedIn:** [Priyanka Balamurugan](https://www.linkedin.com/in/priyanka-balamurugan-471915382/)

## 🏆 Program

**Datheon Academy — Task 4: AI Chatbot with Streamlit & Google Gemini**

Built with Python, Streamlit, LangChain, and Google Gemini. 🚀

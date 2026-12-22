
import os
import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage

load_dotenv()

st.set_page_config(
    page_title="Datheon AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Datheon AI Chatbot")
st.caption("Powered by Python, Streamlit, LangChain and Gemini")

@st.cache_resource
def load_model():
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY is missing. Please add it to your .env file."
        )

    return ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=api_key,
        streaming=True
    )


if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


if prompt := st.chat_input("Ask me anything..."):
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        full_response = ""

        try:
            llm = load_model()

            conversation = st.session_state.chat_history + [
                HumanMessage(content=prompt)
            ]

            for chunk in llm.stream(conversation):
                if isinstance(chunk.content, str):
                    full_response += chunk.content

                elif isinstance(chunk.content, list):
                    for part in chunk.content:
                        if isinstance(part, dict) and part.get("text"):
                            full_response += part["text"]

                response_placeholder.markdown(full_response + " ▌")

            response_placeholder.markdown(full_response)

            st.session_state.chat_history.extend([
                HumanMessage(content=prompt),
                AIMessage(content=full_response)
            ])

            st.session_state.messages.append({
                "role": "assistant",
                "content": full_response
            })

        except Exception as error:
            st.error(f"Could not generate a response: {error}")

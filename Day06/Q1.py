
import streamlit as st
from langchain.chat_models import init_chat_model
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage
import os

from dotenv import load_dotenv
load_dotenv()

if "messages" not in st.session_state:
    st.session_state.messages = []

st.sidebar.title("Options")

provider = st.sidebar.selectbox(
    "Select LLM Provider",
    ["Groq", "LM Studio"]
)

if provider == "Groq":

    LLM = "openai/gpt-oss-20b"

    llm = init_chat_model(
        LLM,
        model_provider="groq",
        api_key=os.getenv("GROQ_API_KEY")
    )

else:

    llm = ChatOpenAI(
        model="local-model",
        base_url="http://localhost:1234/v1",
        api_key="lm-studio"
    )

Ques = st.chat_input("Ask anything")

if Ques:

    st.session_state.messages.append(
        {"role": "user", "content": Ques}
    )

    chat_history = []

    for message in st.session_state.messages:

        if message["role"] == "user":
            chat_history.append(
                HumanMessage(content=message["content"])
            )

        else:
            chat_history.append(
                AIMessage(content=message["content"])
            )

    response = llm.invoke(chat_history)

    st.session_state.messages.append(
        {"role": "assistant", "content": response.content}
    )

for message in st.session_state.messages:

    if message["role"] == "user":
        st.markdown("**You:**")
    else:
        st.markdown("**AI Assistant:**")

    st.write(message["content"])


import streamlit as st
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
import os

load_dotenv()

LLM = "openai/gpt-oss-120b"

llm = init_chat_model(
    LLM,
    model_provider="groq",
    api_key=os.getenv("GROQ_API_KEY")
)

st.title("Text File Chatbot")

file = st.file_uploader("Upload Text File", type=["txt"])

if file:

    text = file.read().decode("utf-8")

    if len(text.encode("utf-8")) > 4096:
        st.error("File size must be below 4 KB")

    else:
        st.success("File uploaded successfully")

        st.subheader("File Content")
        st.write(text)

        question = st.text_input("Ask your question")

        if st.button("Submit"):

            prompt = f"""
            Answer the question only using the given context.

            If the answer is not available in the context,
            reply: Answer not found in the given text.

            Context:
            {text}

            Question:
            {question}
            """

            response = llm.invoke(prompt)

            st.subheader("Answer")
            st.write(response.content)

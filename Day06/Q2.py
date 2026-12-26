import os
import pandas as pd
import pandasql as ps
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
load_dotenv()
LLM = "groq:openai/gpt-oss-20b"
llm = init_chat_model(LLM, api_key=os.getenv("GROQ_API_KEY"))

filepath = input("Enter path of CSV file to process: ")
df = pd.read_csv(filepath)

# print("Schema:\n", df.dtypes)
print("\nData:\n", df)

while True:
    question = input("\nAsk anything about this data: ")
    if question == "exit":
        break
    prompt = f"""
        You are a SQLite Database expert.
        Write SQL query to answer the user question.
        Table: data
        Schema:
            {df.dtypes}
        User Question: {question}
        Instructions: 
            - Generate SQL query only in plain text format and nothing else.
            - If you cannot generate SQL query, then output "ERROR" only.
    """
    sql = llm.invoke(prompt)
    if sql.content == "ERROR":
        print("Some error occurred")
        continue
    print("SQL: ", sql.content)
    result = ps.sqldf(sql.content, {"data": df})
    print(result)

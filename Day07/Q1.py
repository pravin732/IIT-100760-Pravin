
import os
import pandas as pd
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain.agents import create_agent

load_dotenv()

df = pd.read_csv("students.csv")

@tool
def search_student(roll_no: int):
    """Search student details using roll number."""
    student = df[df["roll_no"]  == roll_no]

    if student.empty:
        return "Student not found"

    return student.to_dict(orient="records")[0]


@tool
def check_marks(roll_no: int):
    """Get student marks in all subjects."""
    student = df[df["roll_no"] == roll_no]

    if student.empty:
        return "Student not found"

    return student[["python", "java", "dbms"]].to_dict(orient="records")


@tool
def calculate_percentage(roll_no: int):
    """Calculate student percentage."""
    student = df[df["roll_no"] == roll_no]

    if student.empty:
        return "Student not found"

    marks = student[["python", "java", "dbms"]].iloc[0]
    percentage = marks.mean()

    return f"Percentage: {percentage:.2f}%"


@tool
def check_result(roll_no: int):
    """Check whether student is Pass or Fail. Passing marks are 40 in each subject."""
    student = df[df["roll_no"] == roll_no]

    if student.empty:
        return "Student not found"

    marks = student[["python", "java", "dbms"]].iloc[0]

    if all(marks >= 40):
        return "PASS"

    return "FAIL"


llm = ChatGroq(
    model="openai/gpt-oss-20b",
    api_key=os.getenv("GROQ_API_KEY")
)

tools = [
    search_student,
    check_marks,
    calculate_percentage,
    check_result
]

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="You are a Student Assistant Agent. Help users search student details, check marks, calculate percentage and check results. Use the available tools to answer accurately."
)

while True:
    question = input("\nAsk Student Assistant (type exit to stop): ")

    if question.lower() == "exit":
        break

    response = agent.invoke({
        "messages": [{"role": "user", "content": question}]
    })

    print("\nAssistant:", response["messages"][-1].content)

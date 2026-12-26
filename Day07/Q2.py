from langchain.tools import tool


@tool
def cal(expression:str)->str:
    """this is the funtion which is used to calulate the simple addition
    example: 5+5=10 
    """



    result = eval(expression)
    return str(result)



print(cal.invoke({"expression": "5+10"}))
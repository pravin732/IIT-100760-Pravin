import pandas as pd
from pandasql import sqldf

emp = pd.read_csv("emp_hdr.csv")
while True:
    print("Enter SQL Query:")
    query = input()

   
    if query=="exit":
        break
    query = sqldf(query, {"emp": emp})
    print("\nResult:")
    print(query)
 
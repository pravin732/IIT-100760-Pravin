from pydantic import BaseModel, Field 

class emp(BaseModel):
    id:int=Field(gt=0)
    name:str=Field(max_length=40)

empid=int(input("Enter The Id Of Emp:-"))
empname=str(input("Enter The Name:-"))
e1 =emp(id=empid,name=empname)
print(e1)
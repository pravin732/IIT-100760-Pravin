A =input("Enter The Number")
numbers = [int(num.strip()) for num in A.split(",")]
even=0
odd=0
for int in numbers:
    if int % 2==0:
        even+=1

    else:
        odd+=1

print("Even:",even)
print("Odd:",odd)
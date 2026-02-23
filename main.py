num1=int(input("enter your english number"))
if(num1>=60): 
   grade = "grade b"
elif(num1>=90):
    grade = "grade a"
elif(num1>=70):
    grade = "grade c"
else:
    grade="fail"
print(grade)

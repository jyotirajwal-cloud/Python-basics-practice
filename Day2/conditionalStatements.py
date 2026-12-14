#Conditional statements
# if if else elif

age=20
if age>=18:
    print("Eligible for vote")
else:
    print("Not eligible for vote")


if True:
    print("True condition")
else:
    print("False condition")

if 1:
    print("True condition")
else:
    print("False condition")

num=10
if num%2==0:
    print("Even")
else:
    print("Odd")

print("Even") if num%2==0 else print("Odd")

a=20
{print("hello"),print("world")} if a>=10 else {print("hello"),print("Python")}

weekno=1

if weekno==1:
    print("Sunday")
elif weekno==2:
    print("Monday")
elif weekno==3:
    print("Tuesday")
else:
    print("Invalid")




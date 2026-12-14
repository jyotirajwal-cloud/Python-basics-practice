# Concatenation

print(10+10) #20
print(12.3+10.5) #22.8
print(10+10.5) #20.5

print('Welcome'+'python') #Welcomepython

print(True+5) #6 True=1 False=0
print(False+5) #5
print(True+True) #1+1=2

#print(10+'Welcome') #type Error- not valid

#Formatting Data
name="Jyoti"
age=30
salary=40000

print(name,age,salary)

print("Name is: ",name)
print("Age is: ",age)
print("Salary is: ",salary)

print("Name is :%s Age is:%d Salary is:%g "%(name,age,salary))

# %s-string %d-integer %g float

print("Name is {} Age is {} Salary is {} " .format(name,age,salary))
print("Age is {} Name is {} Salary is {} " .format(age,name,salary))
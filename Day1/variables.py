########## Example 1 #########
a=10
b=5.5
print(a)
print(b)

print(a,b)

############ Example 2 #########

a=10
b=6.8
c='Welcome'

print(a)
print(b)
print(c)

a,b,c=10,6.8,'Welcome'

print(a,b,c)

####### Example 3 #######
a=100
b=100
c=100
print(a,b,c)
a=b=c=100
print(a,b,c)

####### Example 4 #######
x=1
y=2
print(x,y) #1 2
y,x=x,y
print(x,y) #2 1

####### Example 4 #######
a=10
print(a)

del a #deletes a
print(a)    #nameError

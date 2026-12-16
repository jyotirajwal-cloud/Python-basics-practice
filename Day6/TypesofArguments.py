# Example

# def func(i,j):
#     print(i,j)
#
# func(10,20)     # Positional arguments
# func(j=33,i=44)      # Keyword arguments

# Ex2
# def func(i,j=10):
#     print(i,j)
#
# func(100)   # will take default value for j
# func(100,200) #will replace default value of j with 200

# Ex3
# def func(a,b,c):
#     print(a,b,c)
#
# func(10,20,30)
# func(a=10,b=20,c=30)
# func(b=20,a=10,c=30)
#
# func(10,20,c=30)
# func(10,b=20,c=30)
# func(10,b=20,30)    #Error- wrong as positional operator must appear before any keyword argument

# Ex- func can return multiple values
def largest(a,b):
    if a>b:
        return a,b
    else:
        return b,a
print(largest(100,10))
print(largest(100,200))

res=largest(10,20)
print(res)
print(type(res)) #returning Tuple




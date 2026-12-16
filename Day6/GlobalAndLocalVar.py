#ex1
# global_var=30   # global variable
#
# def func():
#     local_var=10    # local variable
#     print(local_var)
#     print(global_var)
#
# func()

# print(local_var)    # invalid
# print(global_var)

#Ex2-same variable name
# xy=100  # global var
#
# def cool():
#     xy=300  # local var
#     print(xy)
# cool()
#--------------------------------------
# xy=100  # global var
#
# def cool():
#     global xy
#     xy=300  # becomes global var
#     print(xy)
# cool()
# print(xy)   #global var value has been changed in above function

#Ex

def cool():
    global x    #can declare global var inside function with global keyword
    x=3
    print(x)
cool()
print(x)


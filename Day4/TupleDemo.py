#Example1 Creating tuple
# mytuple=('apple','banana','orange')
# print(mytuple)
from Day4.ListDemo import myList

#access items
# mytuple=('apple','banana','orange')
# print(mytuple[1])
# print(mytuple[-1])

#range of indexes
# mytuple=('apple','banana','cherry','orange','kiwi','melon','mango')
# print(mytuple[2:5]) #('cherry', 'orange', 'kiwi')
# print(mytuple[:5])  #('apple', 'banana', 'cherry', 'orange', 'kiwi')
# print(mytuple[-4:-1])   #('orange', 'kiwi', 'melon')

#changing tuple items
#by default tuple does not allow you to change values bcoz it is immutable
#but there is hack or work around
# convert tuple-> list(modify items)-> tuple
# mytuple=('apple','banana','cherry')
# mylist=list(mytuple)
# mylist[0]='orange'
# mytuple=tuple(mylist)
# print(mytuple)

#reading tuple items using loop
# mytuple=('apple','banana','cherry')
# for i in mytuple:
#     print(i)

#check if item exists
# mytuple=('apple','banana','cherry')
# if 'banana' in mytuple:
#     print("yes")
# else:
#     print("no")

#tuple length
# mytuple=('apple','banana','cherry')
# print(len(mytuple))

#copy,join/conbine tuples
# mytuple=('apple','banana','cherry')
# mytuple1=mytuple
# print(mytuple1)
#
# del mytuple1    #deletes tuple
#
# mytuple2=('a','b','c')
# mytuple3=(1,2,3)
# tuple3=mytuple2+mytuple3
# print(tuple3)

#compare 2 tuples
mytuple2=('a','b','c')
mytuple3=(1,2,3)
if mytuple2==mytuple3:
    print("tuples are equal")
else:
    print("tuples are not equal")

#same for lists

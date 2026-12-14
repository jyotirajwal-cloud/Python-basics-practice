#Example How to create a list

# myList1=[10,20,30,40,50]
# print(myList1)
# myList2=['apple','banana','cherry']
# print(myList2)
# myList3=['apple',20,'banana',40]
# print(myList3)
# myList4=list()
# print(myList4)

#Example2- accessing item from the list
# myList=['apple','banana','cherry']  #index starts from 0
#
# print(myList[0])
# print(myList[2])
# print(myList[-1])   #last item
# print(myList[-2])   #second last item

#Example 3- Range of indexes
# myList=['apple','banana','cherry','orange','kiwi','melon','mango']
# print(myList[2:5])  #['cherry', 'orange', 'kiwi']
#
# print(myList[-4:-1])    #['orange', 'kiwi', 'melon']

#Example 4- Change item value
# myList=['orange', 'kiwi', 'melon']
# myList[0]='apple'
# print(myList)

#Example 5- read the list item
# myList=['orange', 'kiwi', 'melon']
#
# for i in myList:
#     print(i)

#Example 6- Check if item already exists
myList=['orange', 'kiwi', 'melon']
if 'orange' in myList:
    print('orange is in the list')
else:
    print('orange is not in the list')

#Example 7- find total no of items
myList=['orange', 'kiwi', 'melon']
print(len(myList))  #3

# append() insert()
myList=['orange', 'kiwi', 'melon']
# myList.append('apple')
# print(myList)
# myList.insert(1,'banana')
# print(myList)
# myList.pop(1) #removes the item from list
# print(myList)

#del keyword not a function
# del myList[1] #deletes the item
# print(myList)

# myList.clear()
# print(myList)

#copy list
myList1=list(myList)
myList2=myList.copy()
print(myList1)
print(myList2)

#combine/join 2 lists
list1=['a','f','h']
list2=['1','2','3']
list3=list1+list2
print(list3)

#join using loop
for i in list2:
    list1.append(i)
print(list1)

#join using extend
list1.extend(list2)
print(list1)

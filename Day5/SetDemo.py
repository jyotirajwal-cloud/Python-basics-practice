#set is a collection of unordered and unindexed. It is mutable
# set={'apple','banana','mango'}
# print(set)

#accessing items
# set={'apple','banana','mango'}
# for i in set:
#     print(i)

#item exists
# myset={'apple','banana','mango'}
# print('banana' in myset)
# print('bana33na' in myset)

#adding items to set
#add()- add single item  update()-add multiple items
# myset={'apple','banana','cherry'}
# myset.add('orange')
# print(myset)    #{'cherry', 'orange', 'apple', 'banana'}
# myset.update(['mango','grapes'])
# print(myset)    #{'mango', 'cherry', 'grapes', 'banana', 'apple', 'orange'}

#Find no of items in a set
# myset={'apple','banana','cherry'}
# print(len(myset))

#remove item
# myset={'apple','banana','cherry'}
# myset.remove('banana')
# print(myset)
# myset.remove('xyz')     #Error= KeyError: 'xyz'

# myset.discard('banana')
# print(myset)
# myset.discard('xyz')    #wiil not throw any error


#remove and discard are same but discard will not throw any error on retrieving
#non existing element like 'xyz'

#clear set data
# myset={'apple','banana','cherry'}
# myset.clear()
# print(myset)
#
# del myset   #deletes the variable
# print(myset) #error

#join the sets
set1={'a','b','c','d'}
set2={1,2,3,4,5}
set3=set1.union(set2)
print(set3)

set1.update(set2)
print(set1)


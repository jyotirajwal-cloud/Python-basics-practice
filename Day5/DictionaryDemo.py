#Dictionary- collection which is unordered, changeable(mutable)and indexed
#Key Value pair

# dic={101:'a',102:'b',103:'c'}
# print(dic)  #{101: 'a', 102: 'b', 103: 'c'}
# print(dic.keys())
# print(dic.values())
# print(dic.items())

#Access items from dictionary
# dic={
#     "brand":"Hyundai",
#     "model":"i10",
#     "year":2021
# }
# print(dic["brand"]) #Hyundai
# print(dic["year"])  #2021
#
# a=dic.get("model")
# print(a)

#Change values
# dic= {"brand": "Hyundai", "model": "i10", "year": 2020}
# dic["year"] = 2021
# print(dic)

#reading items form dictionary
# dic= {"brand": "Hyundai", "model": "i10", "year": 2020}

# for i in dic:
#     print(i)    #prints keys from dic

# for i in dic:
#     print(dic[i])   #prints values from dic

# for i in dic.values():
#     print(i)    #prints values from dic

# for x,y in dic.items():
#     print(x,y)  #prints keys along with the values

#check key exists or not
# dic= {"brand": "Hyundai",
#     "model": "i10",
#     "year": 2020
# }
# if "brand" in dic:
#     print("Exist")
#     print(dic["brand"])
# else:
#     print("Not Exist")

#find no of items in dic
# print(len(dic))

#adding items to dictionary
# dic= {"brand": "Hyundai",
#     "model": "i10",
#     "year": 2020
# }
# dic["color"]="red"
# print(dic)
#remove item
# dic.pop("year")
# print(dic)

#or
# del dic["year"]
# print(dic)

#copying dictionary
dic1= {"brand": "Hyundai",
    "model": "i10",
    "year": 2020
}
dic2=dic1.copy()
print(dic2)
#OR
dic2=dic1
print(dic2)

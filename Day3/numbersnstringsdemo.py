#find maximum out of numbers
#max()- returns max value
# print(max(10,55,2,78,45,60))    #78
# print(max(5.5,4.6,70.5,30.5))   #70.5

#min()- return minimum value
# print(min(10,55,2,78,45,60))    #2
# print(min(10.5,55.1,2.6))   #2.6

#ways to create string variable
# s='welcome'
# s="welcome"
# s=str('welcome')
# s=str("welcome")

#creating empty string variable
# name=''
# name=""
# name=str()

#mutable- can change the value of variable
#immutable- cannot change the value of variable
# String is immutable

# str1="welcome"
# print((id(str1)))   #1639087807808
#
# str1=str1+"to Python"
# print(id(str1))     #1639087877872

#if value is changed after updation then it is immutable

#example
# str='welcome'
# print(str*3) #3times it will print the string

#slicing
# starting index= starts from 0
# ending index= starts from 1

# str=('welcome')
# print(str[1:3]) #el
# print(str[2:])  #lcome
# print(str[:6])  #welcom =here starting index is 0 by default
# print(str[1:-1])    #elcom = -1 cut/remove last element
# print(str[1:-2])    #elco = last 2 char removed
# print(str[1::2])

#example- ord() and chr()
# print(ord('A')) #returns the ASCII code of character
# print(chr(65))  #returns character represented by  a ASCII number
#
# #Example- max() min() len()
# print(max("abc"))   #c
# print(min("abc"))   #a
# print(len("welcome"))   #7

#Example- in, not in operators - returns True/False
# s='Welcome'
#
# print('come' in s)  #True
# print('ddome' in s)  #False
#
# print('come' not in s)  #False
# print('ddome' not in s)  #True
#
# sb='elc'
# b='come' in s
# print(b)    #True
# print(sb in s)  #true

#Example
s="Welcome to python"
st="222347"

# print(s.isalnum())  #False
# print(st.isalnum())  #True
#
# print("welcome".isalpha())   #true
# print("2343".isdigit()) #true
#
# print("first number".isidentifier()) #reserved keywords in python
# print(s.islower())
# print("WELCOME".isupper())
# print(" ".isspace())

#example- searchin of Substrings

# s="Welcome to python"
#
# print(s.endswith("thon"))   #True
# print(s.startswith("good")) #False
# print(s.find("come"))   #3 returns the index
# print(s.find("jdfce"))  #-1 not found
#
# print(s.count("t")) # 2 returns nu of occurences of substring in main string

#Example- conversion of string
s= "String in PYTHON"
s1=s.capitalize()
print(s1)

s2=s.title()

s3=s.swapcase()
print(s3)

s4=s.replace("in",'on')
print(s4)

#Example reverse  a string
s="welcome"
rev_str=""
for i in s:
    rev_str=i+rev_str
print("Reverse string is ", rev_str)

#reverse using slicing
s="welcome"
rev_str=s[::-1] # s[0:7:-1]
print("Reverse string is ", rev_str)

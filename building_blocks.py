#building_blocks.py
#by: Chinna
#Date: 13/04/2026
#trainer : Aiden

from random import randint


#note the naming convention
building_blocks = ""

#building block #2 - variables

name = "Chinna"
n = 1234
f = 1.2345

#python has types
n = 99
n = "ninety nine"

#pythonic (unique to python)
#you can create a large numbers
n= 3333434343434311111111111111342432432442


#building block #3 - expression
a=10
b=20

answer = a+b*20-15/3*2 ** 3

#pythonic - you can multiply a string
print ("*" * 50)

#buildig block #3 - condition
#most languages white space is ignored but not in python

a=10
b=20

if a < b:
    print ("a is less than b")
           
else:
    print ("a is greater than b")
           
n=5
if n < 5:
    print ("small")
elif n < 7:
    print ("med")
else:
    print ("large")

#building block #5 - loop
n=1

while n<10:
    print (n)
    #n=n+1
    n+=1  #shortcut equivalent to n=n+1

#building block #6 - arrat - list
lst = [1, 4, 3, 2, 9, 8, 7]

#pythonic - python has a number of list -like constructs 
print (lst[1])  #list index starts at 0 - lst[1] is the second item in list
print (len (lst))

#pythonic - python supports negative index
print (lst[-1])
print ("*" * 50)

#iterate or loop through the list using for 
for i in lst:
    print (i)

#standard library funcitons
#you must import
r=randint(1,10)
print (r)


#there are hunderes of 1000s of libs
#pypi.org

def greet():
    print ("hello" + name)

greet("Chinna")


#if a funciton does a calculation

#list can have a different elements
#lists are heterogenous
lst = [3,3.0, [1,1,1], "tow"]

#py is an object oriented programming languages
#the values(data) and functions(methods) for an data type
#are encapsulated in the object

name="Chinna"
print (name.upper())

#strings
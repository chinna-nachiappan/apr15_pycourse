#basic_data_structures.py

#list creation
lst = [1,2,3,4,5,6]

print(len(lst))

print (lst[0])
print (lst[-1])

for item in lst:
    print (item)

#there is a built-in funciton called "list"
#in python we don't get an error if we reassign an existing item

print(lst)


#Dictionary
d = {
    "id": 10000,
    "name": "Chinna",
    "email": "chinna@gmail.com",
    "active": True
}


print (d)
print (d["email"])
print (d["id"])

print (d.keys())

#code crashes if there is a runtime error 
#print (d["xxxxx"])

print ("finished")

print (len(d))

for item in d:
    print (f"{item} \t {d[item]}" )
    print (item, d[item])



#tuples are immutable
#we can't modify the tuple as its a hard coded
#In python a lot of things are immutable (can't be changed)
t=(1,2,3,4,5)
f=(1,2,3)
print (t)
print (len(t))
print (t[0])
print (t[-1])

for i in t:
    print (i)

d["phone"] = "0851000255"

#tuples are immutable
#how system aware its tuples or list ?
#t[1] = 999


#py uses immutable objects for 2 main reasons
#1. if somethings can't be changed then python can 
#optimise the memory
#2. if somethngs can't be canged it eliminates of lot
#of potential bugs


#SETS
#data structres where there is only one of each item
s = {1,1,1,1,3333,3,4,5,6,7,7,7,3,4}
a = {1, 1, 1, 1, 3333, 3, 4, 5, 6, 7, 7, 7, 3, 4}   #good coding style
print (s)
print (a)

print (len(s))

for i in s:
    print (i)


#list
#dictionaries
#tuples (immutable)
#sets

#converting one data structure to another 
#there is a built in funciton for conversion
s = "10"
answer = int(s) * 5

print (answer)

print (int ("10") * int ("5"))


lst = [1,2,3]
t = tuple (lst)


#sets { }
#tuple ()
#list []



d0 = 1
d1 = 2
finalAMoutn = 30
#3d = 2  #not allowed in PY

keys = ["id", "name", "email"]
values = [100, "Chinna", "chinna@gmail.com"] 

d = dict(zip(keys, values))
print (d)

print (zip(keys, values))

name = input ("What is your name?")

print (f"WELCOME {name}")

n = int (input ("how many repeats"))

print (n *5)

f = float (input ("Enter the weight:"))

print (f)












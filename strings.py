
from random import randint

#inline conditional
r=randint(1,10)

print (r)

if r<5:
    print (f"{r} is small")
else:
    print (f"{r} is large")

print (f"{r} is {"small" if r <5 else "large"}")

print ("-" * 50)
lst = [10,5,6,7,4,6]

for n in lst:
    print (n, "*" * n)

#\n - newline
#\r - is a carriage return
#\" - puts in a double quote

message = "press the \"red\" button"

#\\puts a single slash character into my string
filename = "c:\\my files\\files.txt"
print (filename)

#single quotes and double quotes dot he same thing

name= "Chinna"
print (name)

print (len(name))
for c in name:
    print (c)

    





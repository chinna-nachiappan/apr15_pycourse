#import investigation.py

#you can use a wildcard to import
from random import *

r = randint(1, 10)

print (r)
def greet (name, greeting="Welcome", repeat=1):
    for _ in range(repeat):
        print (f"{greeting} {name}")



#Dunder Values
#double underscore before and after

print (f"__name__ = {__name__}")

greet ("Chinna", "Failte", 3)

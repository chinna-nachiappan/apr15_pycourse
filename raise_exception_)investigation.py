#raise_exception_investigation .py

def greet(name):
    
    if isinstance(name, str):
        print ("Welcome {name}")
    else:
        raise TypeError("You need to supply a string")
    
#we raise errors to encourage who ever is calling out code
#to use try and catch

greet ("Chinna")

greet(12)


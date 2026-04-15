#decorator_investigation.py

#decotrators are indictored usign @

#a decorator

def wrapper_funcation(func):
    def wrapper(*args, **kwargs):
        print ("About to call the function")
        func(*args, **kwargs)
        print ("After calling the function")
        
    return wrapper

    

@wrapper_funcation
def greet(name):
    print (f"Welcom {name}")
    
                
greet("Alan")
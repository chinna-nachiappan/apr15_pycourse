#exception_investigation.py

from random import randint


a = 10
b = 0
lst = [1, 2, 3, 4]
n = "ninety nine"
answer = 0

r = randint(1, 4)

try:
    if r == 1:
        answer = int(n)
    elif r == 2:
        answer = lst[4]
    elif r == 3:
        answer = a / b
    else:
        answer = 42

#Catch all exception should be last
    
except ZeroDivisionError:
    print ("you can't divide by zero")
    answer = 1
except IndexError:
    print ("Index out of range")
    answer = lst[-1]
except Exception as ex:
    print ("something went wrong")
    print (ex)
finally:
    #this code gets called no 
    


print (f"The answer is {answer}")
print ("Finished")

#divisiable by 0 error
#answer = a/b

#out of range for arrary error
#answer = lst[3]

#answer = int(n)
    

#use exception instead
"""
    try:
        dosomething()
        dosomethingelse()
            
    except:
        #error handering loop
        pass  
"""


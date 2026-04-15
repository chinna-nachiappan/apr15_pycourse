#parameter_investigation.py


#after : we need a indent as a must
#pas is the no operation happends, place holder
#named vs positional parametersl - is fairly pythonic
def greet(name="Chinna", greeting="Vanakkam", repeat=1):
    #TBD finish this...
    #pass
    
    #print (f"Welcome {name}")
    for i in range(repeat):
        print (f"{greeting} {name}")



greet("Ben", "welcome")
greet("Carol", "hello")
greet("Suresh", "Bienvienu")

#order don't matter
greet(greeting="Failte")
greet(greeting="Failte", name="Zoe")
greet(greeting="Failte", name="Zoe", repeat=4)
greet(name="Ramesh", repeat=4)

#positional and named parameters
greet ("Chinna")



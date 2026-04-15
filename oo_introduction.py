#oo_introduction.py

#car has funcitons  like PY
#car has many properites like color, make, et..  same as PY

#goals

s = "Chinna"
print (s)

class Car():
    
    def __init__(self, make, model, engine_size):
        print ("creating a new car")
        self.make = make
        self.model = model
        self.engine_size = engine_size
    
    def __str__(self):
        return f"{self.make} {self.model} {self.engine_size}" "string representation of the car"
        
    def start(self):
        print (f"starting... {self.make} {self.model}")
        
        

mycar = Car("Nissan", "Micra", 1400 )

print (mycar.make)
print (mycar.model)
print (mycar.engine_size)

mycar2 = Car("Mercedes", "SLK", 1400 )

print (mycar.make)
print (mycar.model)
print (mycar.engine_size)

value = 9999

print (mycar)

t = Truck()
    pass

print (MAX_ENGINE_SIZE)

MAX_FILES=99
print (MAX_FILES)



class Truck():
    pass




from dataclasses import dataclass

from user import User

"""
class Member()
    def __init__(self, id, name, email, active):
        self.id = id
        self.name = name
        self.email = email
        self.active = active
        pass
   """ 
    
@dataclass
class Member:
    id: int
    name: str
    email: str
    active: bool
    

m = Member(1, "Bob", "bob@gmail.com", True)
print (m.name)
print (m)

if u == u2:
    print ("members are the same")
else
    print ("members are the different")

u = User(1, "Alan", "alan@gmail.com" True)
u2 = User(1, "Alan", "alan@gmail.com" True)

if u == u2:
    print ("users are the same")
else
    print ("users are the different")
    
    



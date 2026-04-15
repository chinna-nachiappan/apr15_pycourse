#set investigation.py

s1 = {1, 2, 3, 3, 4}

print (s1)

c1 = {"red", "blue", "black", "orange"}
c2 = {"blue", "green", "pink", "red"}


colours = c1.union(c2)
print (colours)

both = c1.intersection(c2)
print (both)

print (c1.difference(c2))
print (c2.difference(c1))


print(c1.symmetric_difference(c2))

#python operator overloading
print (c1 | c2)  #union
print (c1 & c2) #intersection

print (c1 - c2) #difference 
print (c1 ^c2) #symmetric difference

print ("-" * 50)


c1 = {"red", "blue", "black", "orange"}
c2 = {"blue", "green", "pink", "red"}
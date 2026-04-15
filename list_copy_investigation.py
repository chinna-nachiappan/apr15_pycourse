#list_copy_investigation.py

lst = list(range(1,11))

print (lst)

cp = lst

print (lst)
print (cp)

cp[0] = 999

print (lst)
print (cp)

print (lst)
print (cp)

print (id(lst))
print (id(cp))

#we can use slicing to copy a list
cp = lst[:]

print (lst)
print (cp)

print (id(lst))
print (id(cp))
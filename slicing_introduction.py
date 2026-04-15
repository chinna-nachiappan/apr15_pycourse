#slicing_introduction.py

lst = list(range(1,11))

print (lst)

print (lst[0])
print (lst[-1])  #to get a last number in an array 

#slicing 
print (lst[2:5]) #[start:stop] start is included stop is excluded
print (lst [:5])
print (lst [5:])
print (lst [0:9:2])
print (lst [0:9:5])

odd_numbers = lst[::2]
print (odd_numbers)
even_numbers = lst[1::2]
print (even_numbers)

#step = -1 reverses
print (lst[::-1])

#Does this work in string?

text = "abcdefghijklmnopqrstuvwxyz"
print (text[0])
print (text[-1])

print (text[5:10])
print (text[:12])
print (text[12:])

print (text[::2])
print (text[::-1])
print (text[:12])
print (text[:12])



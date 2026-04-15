#tuple_investigation.py

#tuple is a immutable list
# reason 1 - optimisation of perfomance 
# resaon 2 - good sw engineering practices 

#t = tuple([1,2,3,4,5,6])
#print (t[0])
#print (t[-1])


#you can'not change a tuple
#t[0] 999

#return multiple values from a function

def process_list(numbers):
    mx = max(numbers)
    mn = min(numbers)
    return (mx, mn)

numbers = [1, 10, 55, 45, 33, 90]

answer = process_list(numbers)

print (numbers)
print (answer)
print (f"max = {answer[0]} min = {answer[1]}")

#use unpacking to get indiviudal variables
(mx, mn) = process_list(numbers)
print (f"max = {mx} min = {mn}")

#you can use a tuple to swap some variables

a = 10
b = 20
print  (f"a = {a} b = {b}")
#swap the variables - traditionally
#t = a
#a = b
#b = t

#use a tuple - no temp
(a, b) = (b,a)
print  (f"a = {a}  b = {b}")

#you might need a tuple with a single item
t = (1)

print (t, type(t))

t = (1, )
print (t, type(t))

t = 1,
print (t, type(t))


lst = ["red", "green", "blue", "orange", "white"]

for index, colour in enumerate (lst):
    print (index, "\t", colour)
    
for item in enumerate (lst, 1):
    print (item[0], "\t", item[1])
    
    

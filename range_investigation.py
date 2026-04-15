#range investigation.python

#10 is "stop"
for i in range(10):
    print (i)

print ("-" * 50)

#start, stop, step
for i in range(1, 10, 2):
    print (i)


#start is inclusive
#stop is exclusive

r = range(1, 11)
l = list(r)
print (l)

l = list (range(1, 11))
print (l)


for i in range(len(l)):
    print (l[i])


#but remember

#pythonic way

for (index, colour) in enumerate(colours):
    print (f"{index + 1} = {colour} ")

    
#file_investigation.py

f = open("test.txt", "w")

print (f)

f.write("Is this working?")

lst = ["Alan", "Bob", "Carol", "Dan"]

for name in lst:
    f.write(f"{name}\n")

f.close()

f = open("test.txt", "r")

#print (len(f))
#lines = f.readlines()

for item in f:
    print (item.strip())

#at this point we reached end of the file
#so f.readlines()
lines = f.readlines()
print (lines)

#py might close file for us - good practise 
f.close()


with open("test.txt", "r") as f:
    for line in f:
        print (line.strip())

        






#mycopy.py

#using python mycopy.py source destination
#open the source file and copy the contents to the destination 

fout = open("new_copy.txt", "w")


with open("test.txt", "r") as f:
    for line in f:
        print (line)
        fout.write(f"{line} \n")
            

fout.close()
f.close()


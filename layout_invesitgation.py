#layout investigation

import numpy as np

data = np.random.randint(1, 10000, (5, 5))
print (data)

for row in data:
    for column  in row:
        
        print (column, "\t", end="")
        
    print ()
    
    print ("*" * 50)
    
    for row in data:
        print (f"{row[0]:10}{row[1]:15}{row[2]:8}{row[3]:20}")
        

print ("-" * 50)


        



#number_investigation.py

n = 10

print (n)

#PY can be ntively handle binary number
n = 0b1000000
print (n)

#hex
n = 0xffff

print (n)

#oct
n = 0x77

print (n)

print (f"{n:o}")

while n > 0:
    print (f"{n:08b}")
    n >>= 1
    
    
name = "Chinna"
city = "Cork"
phone = "087 1254632"

print (f"{'Name':^15} | {'City':^20} | {'Phone':^15}")
print ("   --------------------------------------------------------------------")
print (f"{name:25} {city:20} {phone:15}")

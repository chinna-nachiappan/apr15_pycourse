#list_comprehension_investigation.py

names = ["alan", "bob", "carol", "dan"]
capitalised_names = []

for name in names:
    capitalised_names.append(name.title())
    
print (capitalised_names)


capitalised_names = [name.title() for name in names]
print (capitalised_names)



#odd_numbers = [n for n in numbers if n % 2 == 1]

#print (numbers)
#print (odd_numbers)

#you can hav multiple 

products = ['pen', 'pencil', 'paint']
colours = ['red', 'greeen', 'blue']
product_list = [f"{colour} {product}" for colour in colours for product in products]

print (product_list)
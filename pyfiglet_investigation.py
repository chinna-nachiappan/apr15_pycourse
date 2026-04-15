import pyfiglet
f = pyfiglet.figlet_format("King is back", font="slant")

print (fonts)

for font in fonts:
    f = pyfiglet.figlet_format(font, font=font)
    print(f)
    
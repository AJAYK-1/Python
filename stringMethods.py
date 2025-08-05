# More String methods...
name = "Ajay"

print("Name => ", name)
print("lower case => ", name.lower())
print("upper case => ", name.upper())


# Multiple lines...
multilines = """
Hai,
            Hello World!!!          
"""
print(multilines)

# Capitalize first letter of every word...
print(multilines.title())

# Replace a word with another...
print(multilines.replace("Hai", "Yo"))

print("Length => ", len(multilines))
multilines += '***********  A             '
multilines = '             A  ***********' + multilines
print(multilines)
print("Length => ", len(multilines))

print(multilines.strip())
print(multilines.lstrip())
print(multilines.rstrip())

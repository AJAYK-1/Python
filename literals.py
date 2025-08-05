# Literal assignment...
fname = "Ajay"
lname = "Kumar"

print("Data Type => ", type(fname))
print("Is it string(str)? => ", type(fname) == str)
print("Is an instance of str? => ", isinstance(fname, str))


# Constructor function and concatenation...
fullname = str(fname + " " + lname + "...!")
print("Full Name => ", fullname)


# Casting a number to string...
year = str(2002)
print("Year => ", year)
print("Data Type => ", type(year))


# Statement variable...
statement = "I am " + fullname + ", born in " + year
print(statement)


# Escaping special characters...
sentence = "I'm busy, \t in (job\\studies)...!"
print(sentence)




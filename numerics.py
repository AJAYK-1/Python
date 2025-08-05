import math

# Integer type...
num = 100
new_num = int(90)
print(new_num)
print(type(num))
print(isinstance(new_num, int))


# float type...
cgpa = 6.82
gpa = float(5.56)
print(cgpa)
print(type(cgpa))


# Complex type...
comp = 3 + 4j
print(comp)
print(type(comp))
print("real part => ", comp.real)
print("imaginary part => ", comp.imag)


# Absolute value...
print("Absolute value => ", abs(cgpa))
print("Round => ", round(cgpa))
print(round(cgpa, 1))


# math...
print(math.pi)
print(math.sqrt(16))
print(math.ceil(cgpa))
print(math.floor(cgpa))


# Casting a string into number...
year = "1998"
year_value = int(year)
print(year_value)
print(type(year_value))

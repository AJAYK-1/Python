# Dictionaries...
# Value as key value pairs...
student = {"Name": "Ajay", "Age": 22, "Gender": "Male"}
print(student)

employee = dict(name="Kumar", age=23, position="Full Stack Developer")
print(employee)

print(type(student))
print(len(student))

# Access Items in dictionaries...
print(student["Name"])
print(employee["age"])
print(student.get("Gender"))

# List all keys...
print(student.keys())

# List all values...
print(student.values())

# List of key-value pairs as tuples...
print(student.items())

# verify key exists...
print("Name" in student)
print("Ajay" in student)

# Change values
student["Name"] = "Ajay Kumar"
student.update({"course": "MCA"})

print(student)

# Remove items...
print(student.pop("course"))
print(student)

print(employee.popitem())
print(employee)


# Delete and clear...
del employee["age"]
print(employee)

employee.clear()
print(employee)

del employee


# Copy dictionaries...
# employee = student      # Refernce based...
# print(employee)
# print(student)

# employee["Name"] = "Arun"
# print(student)

employee = student.copy()  # copy without refernce...
employee["Name"] = "Arun"
print(student)
print(employee)

employee = dict(student)  # Another way...
print(employee)


# Nested Dictionaries...
std1 = {"name": "Ajay", "age": 23}
std2 = {"name": "Arun", "age": 25}
students = {"student1": std1, "student2": std2}
print(students)
print(students["student1"]["name"])

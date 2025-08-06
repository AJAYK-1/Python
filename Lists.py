# Lists...
fruits = ["Apple", "Banana", "Grape", "Mango", "Dragon fruit"]

data = ["Ajay", 23, True]

emptyList = []

print("Ajay" in data)
print(fruits)
print(fruits[0])    # First element..
print(fruits[-1])   # Last element...
print(fruits.index("Banana"))   # Index of the element...

print(fruits[0:2])      # 1st[0] -> 2nd[2] element(index 2 not included)...
print(fruits[1:-1])     # 2nd[1] -> 2nd last[-1] element (-1 not included)...
print(fruits[::4])      # 1st and 4th element...
print(fruits[2:])       # 3rd[2] -> last element...
print(fruits[-3:-1])    # [-3] -> [-1] element...

print(len(fruits))      # length of the list...

fruits.append("Pineapple")  # append to list...
print(fruits)

fruits += ["Orange"]    # Another way of appending to the list...
print(fruits)

emptyList += "Ajay"     # save each character of string as list element...
print(emptyList)

fruits.extend(["Watermelon", "Cherry"]) # append multiple elements to list...
print(fruits)

fruits.insert(2, "Guava")      # Insert element at 2nd position...
print(fruits)

fruits[2:2] = ["Lemon", "Blueberry"]    # Insert at 2nd index till 2nd index...
print(fruits)

fruits[1:5] = ["Green apple", "Coconut"]    # Insert at 1st index replacing elements upto 5th index...
print(fruits)

fruits.remove("Coconut")        # Remove specified element...
print(fruits)

print(fruits.pop())        # Removes last element from list...
print(fruits)

del fruits[0]       # Deletes first element...
print(fruits)

print(data)
data.clear()        # Removes all the elements from list...
print(data)

fruits.sort()       # Sorts the list...
print(fruits)

fruits.reverse()    # Reverse the list...
print(fruits)

numbers = [1, 4, 5, 10, 2, 8, 3]
# numbers.sort(reverse=True)
print(numbers)

print(sorted(numbers, reverse=True))    # Sort in reverse order...
print(numbers)

numscopy = numbers.copy()       # Make copy of the list...
copyNums = list(numbers)
mycopy = numbers[:]

print(numscopy)
print(copyNums)
print(mycopy)

print(type(numbers))

mylist = list([1, "Ajay", True])
print(mylist)

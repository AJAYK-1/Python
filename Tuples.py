# Tuples...
# Tuples cannot be changed...
myTuple = tuple((1, 5, 10, 9, 4, 7))

print(myTuple)
print(type(myTuple))

anotherTuple = (11, 15, 20, 19, 14, 17, 20)
print(anotherTuple)


# Add new element to tuple by converting to string...
intoList = list(myTuple)
intoList.append(8)
myTuple = tuple(intoList)
print(myTuple)


# Unpacking Tuple...
(first, *second, rest) = anotherTuple
print(first)
print(second)
print(rest)

print(anotherTuple.count(20))

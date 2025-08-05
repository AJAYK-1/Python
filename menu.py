# Sample menu...
title = "Menu".upper()

print(title.center(24, "-"))
print("Tea".ljust(20, ".") + "$1".rjust(3))
print("Coffee".ljust(20, ".") + "$2".rjust(3))
print("Fresh Lime".ljust(20, ".") + "$1".rjust(3))
print("")

# String Index values...
item = "Cheese cake"
print(item)
print("[0] element => ", item[0])
print("[-1] element => ", item[-1])
print("[1:-1] element => ", item[1:-1])
print("[1:] element => ", item[1:])
print("[:-2] element => ", item[:-2])


print("startswith (C) => ", item.startswith("C"))
print("endswith (d) => ", item.endswith("d"))

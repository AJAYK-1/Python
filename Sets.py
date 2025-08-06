# Sets...
# No duplicates allowed...
# cannot access elements with position or index...
nums = {1, 2, 3, 4, 5}

nums2 = set((1, 2, 2, 3, 4, 4))
print(nums)
print(nums2)
print(type(nums))
print(len(nums))


# True dupe of 1 and False dupe of 0...
num = {1, 2, False, 0, True, 3}
print(num)

print(2 in nums)

# Add a new element...
nums.add(6)
print(nums)

# Add elements from one set to another...
nums3 = {7, 8, 9}
nums.update(nums3)
print(nums)


# Merge sets...
set1 = {1, 2, 3}
set2 = {4, 5, 6}

newset = set1.union(set2)
print(newset)

# Intersection - duplicates...
one = {1, 2, 3, 4}
two = {3, 4, 5, 6}

one.intersection_update(two)
print(one)

# summetric update - keep everything except duplicates...
one = {1, 2, 3, 4}
two = {3, 4, 5, 6}

one.symmetric_difference_update(two)
print(one)

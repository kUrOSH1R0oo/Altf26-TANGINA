# PYTHON ARRAYS

# KEY CHARACTERISTICS
# Homogenous data type, Contiguous memory allocation, Indexed access

# CREATING AN ARRAY
# myarray = arr.array('i', [1, 2, 3, 4, 5])
# import with an a alias

# THE QUICK BRONW FOX JUMPS OVER THE LAZY DOG!!!!!!!!!!!!!!

# empty array
arr1 = []

# with elements
arr2 = [5, 4, 3, 2, 1]

# display all elements
print(arr2)

# accessing specific elements
print(arr2[3]) # Fourth element

print(arr2[4]) # last element
print(arr2[-1]) # last element alternative

print(arr2[0]) # first element

# manipulation
arr2[-1] = 10
print(arr2)

# sum of second and third element

arr2[0] = arr2[1] + arr2[2]
print(arr2)

# Append
arr2.append(6)
print(arr2)

# insert
arr2.insert(0, 8)
print(arr2)

# index

arr2.index(10)
print(arr2.index(6))

# count

print(arr2.count(2))

# p o p

arr2.pop(-1) 
print(arr2) 

# remove

arr2.remove(10)
print(arr2)

# LENGTH

print(len(arr2))

# REVERSE

arr2.reverse()
print(arr2)

# sort

arr2.sort()
print(arr2)

#clear

arr2.clear()
print(arr2)

# extend and copy

arr2 = [5, 4, 3, 2, 1]
arr3 = [6, 7, 8, 9, 10]

arr2.extend(arr3)
print(arr3)
print(arr2)

# remove comma and bracket


for item in arr3:
    print(item)

print()

for i in range(len(arr3)):
    print(arr3[i])

print()

# while loop

i = 0
while (i < len(arr3)):
    print(arr3[i])
    i = i + 1
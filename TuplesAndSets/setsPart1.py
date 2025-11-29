my_set = {1, 2, 3, 'a', 'b'}
my_set.add(6)
print(my_set)

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

# Union
print(A | B)       # Output: {1, 2, 3, 4, 5, 6}

# Intersection
print(A & B)       # Output: {3, 4}

# Difference (A minus B)
print(A - B)       # Output: {1, 2}
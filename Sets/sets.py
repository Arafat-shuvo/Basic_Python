# Sets store unique values
numbers = {1, 2, 2, 3, 4}
other_numbers = {3, 4, 5, 6}

print("Unique numbers:", numbers)
print("Union:", numbers | other_numbers)
print("Intersection:", numbers & other_numbers)
print("Difference:", numbers - other_numbers)

numbers.add(7)
numbers.discard(1)
print("Updated:", numbers)

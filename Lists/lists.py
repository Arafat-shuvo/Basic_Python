# List basics
fruits = ["apple", "banana", "mango"]
print("Original:", fruits)

fruits.append("orange")
fruits[1] = "blueberry"
print("Updated:", fruits)
print("First fruit:", fruits[0])
print("Number of fruits:", len(fruits))

for fruit in fruits:
    print(fruit)

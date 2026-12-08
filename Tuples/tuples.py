# Tuples are ordered and immutable
coordinates = (10, 20)
person = ("Arafat", 33, "Bangladesh")

print("Coordinates:", coordinates)
print("Name:", person[0])
print("Tuple length:", len(person))

x, y = coordinates
print("Unpacked:", x, y)

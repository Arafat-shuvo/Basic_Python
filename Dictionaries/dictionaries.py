# Dictionary key-value pairs
student = {
    "name": "Arafat",
    "department": "EEE",
    "country": "Bangladesh"
}

print("Name:", student["name"])
student["graduation_year"] = 2018
student["department"] = "Information Technology"

for key, value in student.items():
    print(f"{key}: {value}")

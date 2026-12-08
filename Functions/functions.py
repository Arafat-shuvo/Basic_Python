# Defining and calling functions
def greet(name):
    return f"Hello, {name}!"

def add(first, second=0):
    return first + second

print(greet("Python learner"))
print("Sum:", add(10, 20))
print("One number:", add(10))

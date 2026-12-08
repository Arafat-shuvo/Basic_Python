# Basic inheritance
class Animal:
    def speak(self):
        print("This animal makes a sound.")

class Dog(Animal):
    def speak(self):
        print("The dog says: Woof!")

pet = Dog()
pet.speak()

# Day 22 - Python Polymorphism

class Dog:
    def speak(self):
        print("The dog says: Woof!")


class Cat:
    def speak(self):
        print("The cat says: Meow!")


class Cow:
    def speak(self):
        print("The cow says: Moo!")


animals = [Dog(), Cat(), Cow()]

for animal in animals:
    animal.speak()

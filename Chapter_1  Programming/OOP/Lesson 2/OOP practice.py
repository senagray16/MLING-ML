#Inheritance: When child class takes properties of the parent class

class Dog:
    species = "Canis familiaris"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name} is {self.age} years old"

    def speak(self, sound):
        return f"{self.name} says {sound}"

class Russen(Dog):
    def speak(self):
        return f"hey i don't sound like that"

russel = Russen("Russel",11)
print(russel.speak())
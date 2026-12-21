class Dog:
    world = "EARTH"
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def description(self):
        print(f"This is {self.name},A {self.age} Years Old Dog, From {self.world}.")

    def speak(self):
        print(f"Dog says Woof woof")

    def __str__(self):
        return (f"This is {self.name},A {self.age} Years Old Dog, From {self.world}.")

albert = Dog("albert",4)
print(albert.world)

albert.world = "MARS"
print(albert.world)

albert.description()
albert.speak()

print(albert)
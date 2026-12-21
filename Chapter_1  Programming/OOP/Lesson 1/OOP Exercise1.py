"""
Create a Car class with two instance attributes:

.color, which stores the name of the car’s color as a string
.mileage, which stores the number of miles on the car as an integer
Then create two Car objects—a blue car with twenty thousand miles and a red car with thirty thousand miles—and print out their colors and mileage. Your output should look like this:

The blue car has 20,000 miles
The red car has 30,000 miles
There are multiple ways to solve this challenge. To effectively practice what you’ve learned so far, try to solve the task with the information about classes in Python that you’ve gathered in this section.
"""

class Car:
    def __init__(self,color,milage):
        self.color = color
        self.milage = milage

    def description(self):
        print(f"The {self.color} Car has {self.milage} milage.")

    def __str__(self):
        return f"The {self.color} Car has {self.milage} milage."

blue = Car("blue",20000)
red = Car("red",30000)

print(blue)
print(red)
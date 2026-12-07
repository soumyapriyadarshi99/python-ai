# OOP Fundamentals Playground - Exercises Only
# This file contains exercise descriptions for learning OOP concepts.
# Write your code in a separate Python file or directly implement below.
# Four pillars covered: Inheritance, Encapsulation, Polymorphism, Abstraction

# Part 1: Classes and Objects (Exercise 1)
# What needs to be done:
# Create a Cat class with:
# - __init__ method that takes name and color parameters
# - Store name as an instance attribute
# - Store color as an instance attribute
# Then create an instance:
# - Name: whiskers
# - Name value: Whiskers
# - Color value: Grey
# Print output should be:
# Whiskers is a Grey cat

# Part 2: Inheritance (Exercises 2 & 3)
# Exercise 2: Create a Kitten class that inherits from a CatAnimal class.
# - CatAnimal class has __init__(self, name) that sets self.name = name
# - CatAnimal has meow() method returning f"{self.name} says Meow!"
# - Kitten class should add a play() method returning f"{self.name} is playing!"
# Create a Kitten instance and call both meow() and play().
#
# Exercise 3: Modify the Kitten class to use super().__init__(name)
# - to properly call the parent CatAnimal.__init__() method
# - Create a Kitten instance and verify it has the name attribute

# Part 3: Encapsulation (Exercises 4 & 5)
# Exercise 4: Create a Rectangle class with:
# - Private __width and __height attributes (initialized to 0)
# - set_dimensions(w, h) method that validates both width and height are positive
#   - Returns True if successful, False otherwise
# - get_area() method returning width * height
# - get_perimeter() method returning 2 * (width + height)
# Create a Rectangle instance, set dimensions to 4 and 5, then print area and perimeter.
#
# Exercise 5: Direct access attempt
# - Create a BankAccount object
# - Try accessing __balance directly from outside the class
# - Observe the error (this demonstrates encapsulation works!)

# Part 4: Polymorphism (Exercises 6 & 7)
# Exercise 6: Create Duck and Fish classes, both with a swim() method.
# - Create a water_creature() function that accepts any object with a swim() method
# - Call water_creature() with both a Duck and Fish instance
#
# Exercise 7: Use Animal, Dog, and Cat classes from earlier exercises.
# - Create a make_sound(animal) function that calls animal.speak()
# - Test with Dog() and Cat() instances
# - Observe how the same method name produces different results

# Part 5: Abstraction (Exercises 8 & 9)
# Exercise 8: Create an abstract Vehicle class using ABC from abc module.
# - Define an abstract method move() using @abstractmethod
# - Create two concrete subclasses: Car and Bicycle
# - Both should implement move() differently (e.g., "driving" vs "pedaling")
# - Create instances of both and call their move() methods
#
# Exercise 9: Try instantiating the abstract class
# - Try creating an instance of Vehicle directly
# - Observe TypeError and understand why abstraction prevents this

# How to Proceed
# 1. Read each exercise description above
# 2. Write your Python code to implement each exercise
# 3. Test your code by running it
# 4. Come back and I will verify your implementations!
#
# Start with Part 1 Exercise 1 when you are ready.
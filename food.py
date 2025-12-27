from turtle import Turtle
import random

class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle") # Set shape of food object to circle
        self.penup() # Lift pen
        self.shapesize(stretch_wid=0.5, stretch_len=0.5) # Reduce size by half
        self.color("blue") # Set colour to blue
        self.speed("fastest") # Increase speed
        self.refresh() # Update location of food object

    def refresh(self):
        random_x = random.randint(-280, 280)  # Generate random x-coordinate
        random_y = random.randint(-280, 280)  # Generate random y-coordinate
        self.goto(random_x, random_y)  # Make food appear at random coordinates
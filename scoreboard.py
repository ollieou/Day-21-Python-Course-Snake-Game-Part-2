from turtle import Turtle

COORDINATES = (0,270)
ALIGNMENT = "Center"
FONT = ("Courier", 24, "normal")

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0 # Initialise score
        self.color("white") # Set colour to white
        self.penup() # Lift pen
        self.goto(COORDINATES) # Move to top of screen
        self.hideturtle() # Hide turtle arrow
        self.update_scoreboard()

    def update_scoreboard(self):
        self.write(f"Score: {self.score}", align=ALIGNMENT, font=FONT)

    def game_over(self):
        self.goto(0,0)
        self.write("GAME OVER", align=ALIGNMENT, font=FONT)

    def update_score(self):
        self.score += 1 # Increase score by 1
        self.clear() # Remove current score displayed
        self.update_scoreboard() # Replace with new score
        
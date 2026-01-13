from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import time

screen = Screen() # Create new Screen() object
screen.setup(width=600, height=600) # Set screen dimensions
screen.bgcolor("black") # Set background colour
screen.title("My Snake Game") # Set title at top of screen
screen.tracer(0) # Remove default animation

snake = Snake()
food = Food()
scoreboard = Scoreboard()

screen.listen() # Start listening for key press events
screen.onkey(snake.up,"Up")
screen.onkey(snake.down,"Down")
screen.onkey(snake.left,"Left")
screen.onkey(snake.right,"Right")

game_is_on = True # Start the game

while game_is_on:
    screen.update() # Update the user's screen
    time.sleep(0.1) # 0.1-second delay
    snake.move() # Keep moving snake forward by 20 units at a time

    # Detect collision with food
    if snake.head.distance(food) < 15:
        food.refresh() # Add new food object in random location
        scoreboard.update_score() # Increase score by 1
        snake.extend()

    # Detect collision with wall
    if snake.head.xcor() > 280 or snake.head.xcor() < -280 or snake.head.ycor() > 280 or snake.head.ycor() < -280:
        game_is_on = False # End game
        scoreboard.game_over() # Notify user

    # Detect collision with tail
    for segment in snake.segments[1:]: # All segments excluding the head
        if snake.head.distance(segment) < 10:
            game_is_on = False # End game
            scoreboard.game_over() # Notify user

screen.exitonclick()

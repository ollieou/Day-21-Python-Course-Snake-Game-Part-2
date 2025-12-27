from turtle import Turtle

STARTING_POSITIONS = [(0, 0), (-20, 0), (-40, 0)]  # Initial starting coordinates
MOVE_DISTANCE = 20 # Distance moved by snake each time
UP = 90 # Snake bearings ^
DOWN = 270 # Snake bearings v
LEFT = 180 # Snake bearings <
RIGHT = 0 # Snake bearings >

class Snake:

    def __init__(self):
        self.segments = []  # Holds each new_segment object created
        self.create_snake() # Create new snake
        self.head = self.segments[0] # Assign position of head

    def create_snake(self):
        for position in STARTING_POSITIONS:
            self.add_segment(position)

    def add_segment(self, position):
        new_segment = Turtle("square")  # Create new segment object
        new_segment.color("white")  # Set colour
        new_segment.penup()  # Stop drawing
        new_segment.goto(position)  # Set starting position of each object
        self.segments.append(new_segment)  # Add segment to array

    def extend(self):
        # Add new segment at the position of the current last segment
        self.add_segment(self.segments[-1].position)

    def move(self):
        for segment_number in range(len(self.segments) - 1, 0, -1):  # Start / Stop / Step
            # Move each segment to the previous coordinates of segment ahead of it
            new_x = self.segments[segment_number - 1].xcor()
            new_y = self.segments[segment_number - 1].ycor()
            self.segments[segment_number].goto(new_x, new_y)
        self.head.forward(MOVE_DISTANCE)  # Move snake forward by 20 units

    def up(self):
        if self.head.heading() != DOWN: # Prevent snake turning back on itself
            self.head.seth(UP) # Head north

    def down(self):
        if self.head.heading() != UP: # Prevent snake turning back on itself
            self.head.seth(DOWN) # Head south

    def left(self):
        if self.head.heading() != RIGHT: # Prevent snake turning back on itself
            self.head.seth(LEFT) # Head east

    def right(self):
        if self.head.heading() != LEFT: # Prevent snake turning back on itself
            self.head.seth(RIGHT) # Head west
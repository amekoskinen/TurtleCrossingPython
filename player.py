from turtle import Turtle

STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280


class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.color("black")
        self.shape("turtle")
        self.setheading(90)
        self.penup()
        self.goto(STARTING_POSITION)
    def move(self):
        current_y = self.ycor()
        self.goto(0, current_y+MOVE_DISTANCE)
    def new_level(self):
        self.goto(STARTING_POSITION)
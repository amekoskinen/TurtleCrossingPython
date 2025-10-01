from turtle import Turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10

class CarManager(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.shapesize(1,2)
        self.penup()
        self.level = 0
        self.car_random()
    def car_random(self):
        random_color = random.choice(COLORS)
        self.color(random_color)
        random_position = random.randint(-250,250)
        self.goto(300,random_position)
    def move(self, level):
        current_x = self.xcor()
        current_y = self.ycor()
        self.goto(current_x-(STARTING_MOVE_DISTANCE+level*MOVE_INCREMENT),current_y)


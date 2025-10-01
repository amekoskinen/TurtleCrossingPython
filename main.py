import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("white")
screen.tracer(0)
screen.listen()

player = Player()
scoreboard = Scoreboard()

current_loop = 0
all_cars = []
level=0
game_is_on = True

def end_game():
    global game_is_on
    scoreboard.game_over()
    game_is_on = False

screen.onkeypress(player.move, key="Up")
screen.onkeypress(end_game, key="Escape")

while game_is_on:
    time.sleep(0.1)
    screen.update()
    if current_loop == 6-level:
        new_car = CarManager()
        all_cars.append(new_car)
        current_loop = 0
    for car in all_cars:
        car.move(level)
    if player.ycor() == 280:
        scoreboard.win_level()
        player.new_level()
        level +=1
    for car in all_cars:
        if player.distance(car) <=20:
            scoreboard.game_over()
            game_is_on = False
    current_loop += 1




screen.exitonclick()

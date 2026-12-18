from turtle import Screen, Turtle
from paddle import Paddle
from ball import Ball
import time

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Welcome to Pong Game")
screen.tracer(0)

right_paddle = Paddle((350, 0))
left_paddle = Paddle ((-350, 0))
ball = Ball()

screen.listen()
screen.onkey(right_paddle.go_up, "Up")
screen.onkey(right_paddle.go_down, "Down")
screen.onkey(left_paddle.go_up, "w")
screen.onkey(left_paddle.go_down, "s")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    ball.move()

    #Detect collision with ball
    if ball.collides_wall():
        ball.bounce_y()

    #Detect collision with paddles
    if ball.xcor() > 320 and ball.distance(right_paddle) <= 50 or ball.xcor() < -320 and ball.distance(left_paddle) <= 50:
        ball.bounce_x()


screen.exitonclick()
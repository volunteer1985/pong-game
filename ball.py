from turtle import Turtle

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.shape("circle")
        self.penup()
        self.xcor_move = 10
        self.ycor_move = 10

    def move(self):
        new_xcor = self.xcor() + self.xcor_move
        new_ycor = self.ycor() + self.ycor_move
        self.goto(new_xcor, new_ycor)

    def bounce(self):
        self.ycor_move *= -1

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

    def collides_wall(self):
        if self.ycor() > 280 or self.ycor() < -280:
            return True
        else:
            return False

    def bounce_y(self):
        self.ycor_move *= -1

    def bounce_x(self):
        self.xcor_move *= -1
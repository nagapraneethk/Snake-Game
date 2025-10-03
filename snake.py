from turtle import Turtle

START_POSITIONS = [(-20, 0), (-40, 0)]
# START_POSITIONS = [(0, 0), (-20, 0), (-40, 0)]
SNAKE_MOVEMENT = 20


class Snake:
    def __init__(self):
        self.snake = []
        self.create_snake()
        self.head = self.snake[0]

    def create_snake(self):
        tur = Turtle(shape="circle")
        tur.shapesize(stretch_wid=1, stretch_len=1.5)
        tur.penup()
        tur.color("white")
        tur.goto(0,0)
        self.snake.append(tur)

        for position in START_POSITIONS:
            self.add_sq(position)

    def add_sq(self, pos):
        tur = Turtle(shape="square")
        tur.penup()
        tur.color("white")
        tur.goto(pos)
        self.snake.append(tur)

    def move(self):
        for sq in range(len(self.snake) - 1, 0, -1):
            x = self.snake[sq - 1].xcor()
            y = self.snake[sq - 1].ycor()
            self.snake[sq].goto(x, y)
        self.head.forward(SNAKE_MOVEMENT)

    def extend(self):
        self.add_sq(self.snake[-1].position())

    def up(self):
        if self.head.heading() != 270:
            self.head.setheading(90)

    def right(self):
        if self.head.heading() != 180:
            self.head.setheading(0)

    def left(self):
        if self.head.heading() != 0:
            self.head.setheading(180)

    def down(self):
        if self.head.heading() != 90:
            self.head.setheading(270)


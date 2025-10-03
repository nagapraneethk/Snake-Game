from turtle import Turtle


class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.color("white")
        self.hideturtle()
        self.latest_score = 0
        self.high_score = 0
        self.goto(0, 270)
        self.score_update()

    def increase_score(self):
        self.latest_score += 1
        self.score_update()

    def high_score(self):
        if self.latest_score > self.high_score:
            self.high_score = self.latest_score
        self.latest_score = 0
        self.write("Game Over",align="center", font=("courier", 30, "normal"))


    # def game_over(self):
    #     self.goto(0, 20)
    #     self.write("Game Over",align="center", font=("courier", 30, "normal"))

    def score_update(self):
        self.clear()
        self.write(f"Score: {self.latest_score}", align="center", font=("courier", 24, "normal"))

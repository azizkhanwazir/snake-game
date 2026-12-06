from turtle import Turtle

ALIGNMENT = "center"
FONT = ("Arial", 24, "normal")
MESSAGE_FONT = ("Arial", 20, "bold")


class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()

        self.score = 0

        try:
            with open("data.txt", "r") as data:
                self.high_score = int(data.read())
        except (FileNotFoundError, ValueError):
            self.high_score = 0

        self.color("white")
        self.penup()
        self.goto(0, 270)
        self.hideturtle()

        # A second turtle only for the GAME OVER message
        self.message = Turtle()
        self.message.hideturtle()
        self.message.penup()
        self.message.color("white")

        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(
            f"Score: {self.score}  High Score: {self.high_score}",
            align=ALIGNMENT,
            font=FONT
        )

    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score

            with open("data.txt", "w") as data:
                data.write(str(self.high_score))

        self.score = 0
        self.update_scoreboard()

    def increase_score(self):
        self.score += 1
        self.update_scoreboard()

    def game_over(self, final_score):
        self.message.goto(0, -40)
        self.message.write(
            f"GAME OVER\nYour score: {final_score}\nPress SPACE to play again",
            align=ALIGNMENT,
            font=MESSAGE_FONT
        )

    def clear_message(self):
        self.message.clear()
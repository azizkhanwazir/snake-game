from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import time

START_DELAY = 0.15    # slower start (bigger number = slower)
MIN_DELAY = 0.05      # the fastest the game can get
SPEED_STEP = 0.005    # how much faster after each food

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("My Snake Game!")
screen.tracer(0)

snake = Snake()
food = Food()
scoreboard = Scoreboard()

delay = START_DELAY
is_game_over = False
is_paused = False


def end_game():
    global is_game_over
    if is_game_over:
        return                      # already over, do nothing
    final_score = scoreboard.score
    scoreboard.reset()              # saves the high score
    scoreboard.game_over(final_score)
    is_game_over = True


def restart():
    global is_game_over, delay
    scoreboard.clear_message()
    snake.reset()
    delay = START_DELAY
    is_game_over = False


def toggle_pause():
    global is_paused
    is_paused = not is_paused
    if is_paused:
        scoreboard.message.goto(0, -40)
        scoreboard.message.write(
            "PAUSED\nPress SPACE to continue",
            align="center",
            font=("Arial", 20, "bold")
        )
    else:
        scoreboard.clear_message()


def space_pressed():
    # One key, two jobs
    if is_game_over:
        restart()
    else:
        toggle_pause()


screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")
screen.onkey(space_pressed, "space")

game_is_on = True

while game_is_on:
    screen.update()

    # Waiting for SPACE after game over, or while paused
    if is_game_over or is_paused:
        time.sleep(0.05)
        continue

    time.sleep(delay)
    snake.move()

    # Food collision
    if snake.head.distance(food) < 15:
        food.refresh()
        while any(segment.distance(food) < 15 for segment in snake.segments):
            food.refresh()
        snake.extend()
        scoreboard.increase_score()
        delay = max(MIN_DELAY, delay - SPEED_STEP)

    # Wall collision
    if (snake.head.xcor() > 280 or snake.head.xcor() < -280
            or snake.head.ycor() > 280 or snake.head.ycor() < -280):
        end_game()

    # Self collision
    for segment in snake.segments[1:]:
        if snake.head.distance(segment) < 10:
            end_game()
            break

screen.exitonclick()
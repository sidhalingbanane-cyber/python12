import random
import time
import turtle

DELAY = 0.1
CELL_SIZE = 20
HALF_GRID = 280  # Playable area spans [-280, 280]

# Set up the screen
screen = turtle.Screen()
screen.title("Snake Game")
screen.bgcolor("black")
screen.setup(width=620, height=620)
screen.tracer(0)

# Draw border
border = turtle.Turtle()
border.speed(0)
border.color("gray")
border.penup()
border.goto(-HALF_GRID - 10, HALF_GRID + 10)
border.pendown()
border.pensize(2)
for _ in range(4):
    border.forward((HALF_GRID + 10) * 2)
    border.right(90)
border.hideturtle()

# Snake head
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("lime")
head.penup()
head.goto(0, 0)
head.direction = "stop"

# Food
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0, 100)

# Scoreboard
score = 0
high_score = 0
hud = turtle.Turtle()
hud.speed(0)
hud.color("white")
hud.penup()
hud.hideturtle()
hud.goto(0, HALF_GRID + 16)
hud.write("Score: 0  High Score: 0", align="center", font=("Courier", 14, "bold"))

segments = []


def update_hud():
    hud.clear()
    hud.write(
        f"Score: {score}  High Score: {high_score}",
        align="center",
        font=("Courier", 14, "bold"),
    )


def go_up():
    if head.direction != "down":
        head.direction = "up"


def go_down():
    if head.direction != "up":
        head.direction = "down"


def go_left():
    if head.direction != "right":
        head.direction = "left"


def go_right():
    if head.direction != "left":
        head.direction = "right"


def move():
    x, y = head.xcor(), head.ycor()
    if head.direction == "up":
        head.sety(y + CELL_SIZE)
    elif head.direction == "down":
        head.sety(y - CELL_SIZE)
    elif head.direction == "left":
        head.setx(x - CELL_SIZE)
    elif head.direction == "right":
        head.setx(x + CELL_SIZE)


def spawn_food():
    occupied = {(head.xcor(), head.ycor())} | {(seg.xcor(), seg.ycor()) for seg in segments}
    max_steps = HALF_GRID // CELL_SIZE
    while True:
        x = random.randint(-max_steps, max_steps) * CELL_SIZE
        y = random.randint(-max_steps, max_steps) * CELL_SIZE
        if (x, y) not in occupied:
            food.goto(x, y)
            break


def reset_game():
    global score, DELAY
    time.sleep(0.5)
    head.goto(0, 0)
    head.direction = "stop"

    for seg in segments:
        seg.hideturtle()
    segments.clear()

    score = 0
    DELAY = 0.1
    update_hud()


# Keyboard bindings (WASD and Arrow keys)
screen.listen()
screen.onkeypress(go_up, "w")
screen.onkeypress(go_up, "Up")
screen.onkeypress(go_down, "s")
screen.onkeypress(go_down, "Down")
screen.onkeypress(go_left, "a")
screen.onkeypress(go_left, "Left")
screen.onkeypress(go_right, "d")
screen.onkeypress(go_right, "Right")

while True:
    screen.update()

    # Wall collision check
    if abs(head.xcor()) > HALF_GRID or abs(head.ycor()) > HALF_GRID:
        reset_game()

    # Food collision check
    if head.distance(food) < CELL_SIZE:
        spawn_food()

        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("green")
        new_segment.penup()
        segments.append(new_segment)

        score += 10
        if score > high_score:
            high_score = score
        DELAY = max(0.04, DELAY - 0.002)
        update_hud()

    # Move tail segments in reverse order so each follows the segment ahead
    for index in range(len(segments) - 1, 0, -1):
        x = segments[index - 1].xcor()
        y = segments[index - 1].ycor()
        segments[index].goto(x, y)

    if segments:
        segments[0].goto(head.xcor(), head.ycor())

    move()

    # Self-collision check
    for seg in segments:
        if seg.distance(head) < CELL_SIZE // 2:
            reset_game()
            break

    time.sleep(DELAY)
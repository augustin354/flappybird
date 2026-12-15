import tkinter as tk
import random

# ==========================================
# FLAPPY BIRD CLONE - PYTHON TKINTER
# ==========================================

WIDTH = 500
HEIGHT = 700

# Game settings
GRAVITY = 1
JUMP = -10
PIPE_SPEED = 5
PIPE_WIDTH = 70
PIPE_GAP = 170

# Game variables
bird_x = 100
bird_y = 300
bird_size = 30
bird_velocity = 0

pipes = []
score = 0
game_running = True


# ==========================================
# CREATE WINDOW
# ==========================================

window = tk.Tk()
window.title("Flappy Bird Clone")
window.resizable(False, False)

canvas = tk.Canvas(
    window,
    width=WIDTH,
    height=HEIGHT,
    bg="skyblue"
)

canvas.pack()


# ==========================================
# CREATE BIRD
# ==========================================

def draw_bird():
    canvas.create_oval(
        bird_x,
        bird_y,
        bird_x + bird_size,
        bird_y + bird_size,
        fill="yellow",
        outline="black",
        width=2
    )

    # Eye
    canvas.create_oval(
        bird_x + 19,
        bird_y + 6,
        bird_x + 25,
        bird_y + 12,
        fill="black"
    )

    # Beak
    canvas.create_polygon(
        bird_x + bird_size,
        bird_y + 12,
        bird_x + bird_size + 12,
        bird_y + 18,
        bird_x + bird_size,
        bird_y + 22,
        fill="orange"
    )


# ==========================================
# CREATE PIPE
# ==========================================

def create_pipe():
    gap_y = random.randint(150, 500)

    pipes.append({
        "x": WIDTH,
        "gap_y": gap_y,
        "passed": False
    })


# ==========================================
# DRAW PIPES
# ==========================================

def draw_pipes():
    for pipe in pipes:

        x = pipe["x"]
        gap_y = pipe["gap_y"]

        # Top pipe
        canvas.create_rectangle(
            x,
            0,
            x + PIPE_WIDTH,
            gap_y - PIPE_GAP // 2,
            fill="green",
            outline="darkgreen",
            width=3
        )

        # Top pipe cap
        canvas.create_rectangle(
            x - 5,
            gap_y - PIPE_GAP // 2 - 20,
            x + PIPE_WIDTH + 5,
            gap_y - PIPE_GAP // 2,
            fill="green",
            outline="darkgreen"
        )

        # Bottom pipe
        canvas.create_rectangle(
            x,
            gap_y + PIPE_GAP // 2,
            x + PIPE_WIDTH,
            HEIGHT,
            fill="green",
            outline="darkgreen",
            width=3
        )

        # Bottom pipe cap
        canvas.create_rectangle(
            x - 5,
            gap_y + PIPE_GAP // 2,
            x + PIPE_WIDTH + 5,
            gap_y + PIPE_GAP // 2 + 20,
            fill="green",
            outline="darkgreen"
        )


# ==========================================
# DRAW SCORE
# ==========================================

def draw_score():
    canvas.create_text(
        WIDTH // 2,
        50,
        text="Score: " + str(score),
        fill="white",
        font=("Arial", 28, "bold")
    )


# ==========================================
# MOVE BIRD
# ==========================================

def move_bird():
    global bird_y
    global bird_velocity

    bird_velocity += GRAVITY
    bird_y += bird_velocity


# ==========================================
# MOVE PIPES
# ==========================================

def move_pipes():
    global score

    for pipe in pipes:
        pipe["x"] -= PIPE_SPEED

        # Give player a point when bird passes pipe
        if not pipe["passed"] and pipe["x"] + PIPE_WIDTH < bird_x:
            pipe["passed"] = True
            score += 1

    # Remove pipes that are off screen
    pipes[:] = [
        pipe for pipe in pipes
        if pipe["x"] + PIPE_WIDTH > 0
    ]


# ==========================================
# COLLISION DETECTION
# ==========================================

def check_collision():

    # Check ceiling
    if bird_y <= 0:
        return True

    # Check ground
    if bird_y + bird_size >= HEIGHT:
        return True

    # Bird rectangle
    bird_left = bird_x
    bird_right = bird_x + bird_size
    bird_top = bird_y
    bird_bottom = bird_y + bird_size

    for pipe in pipes:

        pipe_left = pipe["x"]
        pipe_right = pipe["x"] + PIPE_WIDTH

        gap_top = pipe["gap_y"] - PIPE_GAP // 2
        gap_bottom = pipe["gap_y"] + PIPE_GAP // 2

        # Check horizontal collision
        if bird_right > pipe_left and bird_left < pipe_right:

            # Check top or bottom pipe
            if bird_top < gap_top or bird_bottom > gap_bottom:
                return True

    return False


# ==========================================
# GAME OVER
# ==========================================

def game_over():

    global game_running

    game_running = False

    canvas.create_text(
        WIDTH // 2,
        HEIGHT // 2 - 50,
        text="GAME OVER",
        fill="red",
        font=("Arial", 40, "bold")
    )

    canvas.create_text(
        WIDTH // 2,
        HEIGHT // 2 + 10,
        text="Score: " + str(score),
        fill="white",
        font=("Arial", 25, "bold")
    )

    canvas.create_text(
        WIDTH // 2,
        HEIGHT // 2 + 60,
        text="Press SPACE to restart",
        fill="yellow",
        font=("Arial", 16, "bold")
    )


# ==========================================
# GAME LOOP
# ==========================================

pipe_counter = 0

def game_loop():

    global pipe_counter

    if not game_running:
        return

    # Clear screen
    canvas.delete("all")

    # Move bird
    move_bird()

    # Create pipes
    pipe_counter += 1

    if pipe_counter >= 100:
        create_pipe()
        pipe_counter = 0

    # Move pipes
    move_pipes()

    # Draw everything
    draw_pipes()
    draw_bird()
    draw_score()

    # Check collision
    if check_collision():
        game_over()
        return

    # Run again
    window.after(20, game_loop)


# ==========================================
# BIRD JUMP
# ==========================================

def flap(event=None):

    global bird_velocity
    global game_running

    if game_running:
        bird_velocity = JUMP
    else:
        restart_game()


# ==========================================
# RESTART GAME
# ==========================================

def restart_game():

    global bird_y
    global bird_velocity
    global pipes
    global score
    global game_running
    global pipe_counter

    bird_y = 300
    bird_velocity = 0

    pipes = []

    score = 0

    pipe_counter = 0

    game_running = True

    game_loop()


# ==========================================
# KEYBOARD CONTROL
# ==========================================

window.bind("<space>", flap)

# Mouse click also makes bird fly
canvas.bind("<Button-1>", flap)


# ==========================================
# START GAME
# ==========================================

game_loop()

window.mainloop()



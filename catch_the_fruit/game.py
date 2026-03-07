# Catch the Falling Fruit
# Use arrow keys to move the basket and catch the fruit!

import random

# Screen size
WIDTH = 600
HEIGHT = 400

# Basket (the box at the bottom)
basket_x = 250
basket_y = 360
basket_width = 100
basket_height = 30
basket_color = (139, 69, 19)  # brown
basket_speed = 5

# Fruit (the circle that falls down)
fruit_x = random.randint(20, 580)
fruit_y = 0
fruit_radius = 15
fruit_color = (255, 0, 0)  # red
fruit_speed = 3

# Score
score = 0


def draw():
    # Clear the screen with sky blue
    screen.clear()
    screen.fill((135, 206, 235))

    # Draw the basket
    screen.draw.filled_rect(
        Rect(basket_x, basket_y, basket_width, basket_height), basket_color
    )

    # Draw the fruit
    screen.draw.filled_circle((fruit_x, fruit_y), fruit_radius, fruit_color)

    # Draw the score
    screen.draw.text("Score: " + str(score), (10, 10), color="white", fontsize=30)


def update():
    global basket_x, fruit_x, fruit_y, score

    # Move basket with arrow keys
    if keyboard.left and basket_x > 0:
        basket_x -= basket_speed
    if keyboard.right and basket_x < WIDTH - basket_width:
        basket_x += basket_speed

    # Move fruit down
    fruit_y += fruit_speed

    # Check if fruit reached the basket
    if fruit_y + fruit_radius >= basket_y:
        if basket_x <= fruit_x <= basket_x + basket_width:
            # Caught it!
            score += 1
            reset_fruit()
        elif fruit_y > HEIGHT:
            # Missed — fruit fell off screen
            reset_fruit()


def reset_fruit():
    global fruit_x, fruit_y
    fruit_x = random.randint(20, 580)
    fruit_y = 0

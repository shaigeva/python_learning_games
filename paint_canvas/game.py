# Paint Canvas
# Click anywhere to draw. Press C to clear the screen.

import random

# Screen size
WIDTH = 600
HEIGHT = 400

# Brush settings
brush_color = (255, 0, 0)  # red
brush_size = 20

# Background color
bg_color = (255, 255, 255)  # white

# This list remembers every dot you draw
dots = []


def draw():
    # Fill the background
    screen.fill(bg_color)

    # Draw every dot
    for dot in dots:
        x = dot[0]
        y = dot[1]
        color = dot[2]
        size = dot[3]
        screen.draw.filled_circle((x, y), size, color)


def on_mouse_down(pos):
    # When you click, add a new dot
    dots.append((pos[0], pos[1], brush_color, brush_size))


def on_key_down(key):
    # Press C to clear all dots
    if key == keys.C:
        dots.clear()

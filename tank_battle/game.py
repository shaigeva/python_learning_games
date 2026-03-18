# Tank Battle
# Move with arrow keys. Press Space to shoot!

import random

# Screen size
WIDTH = 600
HEIGHT = 500

# Your tank
tank_x = 280
tank_y = 450
tank_width = 40
tank_height = 40
tank_color = (0, 180, 0)  # green
tank_speed = 5

# Enemy tank
enemy_x = 280
enemy_y = 30
enemy_width = 40
enemy_height = 40
enemy_color = (220, 0, 0)  # red
enemy_speed = 2
enemy_direction = 1

# Your bullet
bullet_x = 0
bullet_y = 0
bullet_size = 6
bullet_color = (255, 255, 0)  # yellow
bullet_speed = 7
bullet_active = False

# Enemy bullet
enemy_bullet_x = 0
enemy_bullet_y = 0
enemy_bullet_speed = 4
enemy_bullet_active = False
enemy_shoot_timer = 0
enemy_shoot_delay = 90

# Scores
player_score = 0
enemy_score = 0

# Background
bg_color = (50, 50, 50)  # dark gray


def draw():
    screen.fill(bg_color)

    # Draw your tank
    screen.draw.filled_rect(Rect(tank_x, tank_y, tank_width, tank_height), tank_color)

    # Draw enemy tank
    screen.draw.filled_rect(Rect(enemy_x, enemy_y, enemy_width, enemy_height), enemy_color)

    # Draw your bullet
    if bullet_active:
        screen.draw.filled_rect(
            Rect(bullet_x, bullet_y, bullet_size, bullet_size), bullet_color
        )

    # Draw enemy bullet
    if enemy_bullet_active:
        screen.draw.filled_rect(
            Rect(enemy_bullet_x, enemy_bullet_y, bullet_size, bullet_size), enemy_color
        )

    # Draw scores
    screen.draw.text("You: " + str(player_score), (10, 10), color="white", fontsize=28)
    screen.draw.text(
        "Enemy: " + str(enemy_score), (WIDTH - 150, 10), color="white", fontsize=28
    )


def update():
    global tank_x, enemy_x, enemy_direction
    global bullet_x, bullet_y, bullet_active
    global enemy_bullet_x, enemy_bullet_y, enemy_bullet_active, enemy_shoot_timer
    global player_score, enemy_score

    # Move your tank with arrow keys
    if keyboard.left and tank_x > 0:
        tank_x -= tank_speed
    if keyboard.right and tank_x < WIDTH - tank_width:
        tank_x += tank_speed

    # Move enemy tank back and forth
    enemy_x += enemy_speed * enemy_direction
    if enemy_x <= 0 or enemy_x >= WIDTH - enemy_width:
        enemy_direction = -enemy_direction

    # Move your bullet up
    if bullet_active:
        bullet_y -= bullet_speed
        if bullet_y < 0:
            bullet_active = False
        # Check if bullet hit the enemy
        if (
            bullet_x + bullet_size > enemy_x
            and bullet_x < enemy_x + enemy_width
            and bullet_y < enemy_y + enemy_height
            and bullet_y + bullet_size > enemy_y
        ):
            player_score += 1
            bullet_active = False
            enemy_x = random.randint(0, WIDTH - enemy_width)

    # Enemy shoots every few seconds
    enemy_shoot_timer += 1
    if enemy_shoot_timer >= enemy_shoot_delay and not enemy_bullet_active:
        enemy_bullet_x = enemy_x + enemy_width // 2
        enemy_bullet_y = enemy_y + enemy_height
        enemy_bullet_active = True
        enemy_shoot_timer = 0

    # Move enemy bullet down
    if enemy_bullet_active:
        enemy_bullet_y += enemy_bullet_speed
        if enemy_bullet_y > HEIGHT:
            enemy_bullet_active = False
        # Check if enemy bullet hit you
        if (
            enemy_bullet_x + bullet_size > tank_x
            and enemy_bullet_x < tank_x + tank_width
            and enemy_bullet_y + bullet_size > tank_y
            and enemy_bullet_y < tank_y + tank_height
        ):
            enemy_score += 1
            enemy_bullet_active = False


def on_key_down(key):
    global bullet_x, bullet_y, bullet_active
    # Press Space to shoot
    if key == keys.SPACE and not bullet_active:
        bullet_x = tank_x + tank_width // 2
        bullet_y = tank_y
        bullet_active = True

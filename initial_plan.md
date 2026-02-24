# Python Game Teaching Project — Build Plan

## Goal

Create a simple Python game project for teaching a 9-year-old programming. The kid will open the project in VS Code, run a game, and work through tasks that ask him to make small changes to the code. Each task has a hint and a full explanation.

English is not his first language — keep all text simple, short, and clear. Use very basic English words.

## Tech Stack

- **Python** managed with **uv** (no global installs needed)
- **Pygame Zero** (`pgzero`) — a beginner-friendly wrapper around pygame, no boilerplate
- **VS Code** as the editor

## Project Setup

Create a project root with:

```
python-game/
├── pyproject.toml          # uv project config, depends on pgzero
├── README.md               # Short setup instructions for the parent
├── game.py                 # The game (single file)
└── tasks.html              # Task page the kid opens in a browser
```

### pyproject.toml

- Use `uv init` conventions
- Require Python >=3.10
- Single dependency: `pgzero`

### README.md

Short instructions for the parent:
1. Install uv (link to https://docs.astral.sh/uv/)
2. `cd python-game && uv sync`
3. `uv run pgzrun game.py`
4. Open `tasks.html` in browser
5. Open `game.py` in VS Code

## The Game: Catch the Falling Fruit

A simple game using only Pygame Zero's built-in drawing (colored shapes, no image assets needed).

### How it works

- The screen has a sky-blue background
- A "basket" (wide rectangle) sits at the bottom, controlled by left/right arrow keys
- A "fruit" (colored circle) falls from a random x position at the top
- If the fruit reaches the basket → score +1, fruit resets to top
- If the fruit falls past the basket → it just resets (no lives/game over for now)
- Score displays in the top-left corner

### Key code structure

Keep it as flat and simple as possible. No classes. Just top-level variables and the pgzero functions:

```
WIDTH = 600
HEIGHT = 400

# basket variables: x, y, width, height, color, speed
# fruit variables: x, y, radius, color, speed
# score variable

def draw():
    # clear screen with background color
    # draw basket (filled_rect)
    # draw fruit (filled_circle)
    # draw score (screen.draw.text)

def update():
    # move fruit down
    # check if fruit reached basket → score + reset
    # check if fruit fell off screen → reset

def on_key_down(key):
    # nothing needed, we use keyboard polling in update

def update():
    # also handle keyboard.left / keyboard.right to move basket
```

Target: roughly 40-50 lines of well-commented code. Every variable should be at the top with a clear name. Add short comments in simple English.

## tasks.html

A single self-contained HTML file (no dependencies) that the kid opens in a browser. Styled to be clean and friendly with a large font.

### Structure

- Title: "Game Tasks" with a fun emoji
- 6 tasks in order, each one is a card with:
  - **Task**: What to do (1 sentence, very simple English)
  - **Hint** button: Click to reveal a short hint
  - **Show me how** button: Click to reveal the exact code change with before/after

Use `<details><summary>` for the collapsible hints and solutions. Style it nicely with inline CSS — rounded cards, large readable font (18px+), friendly colors.

### The 6 Tasks

1. **Change the background color**
   - Task: "Change the sky color to green"
   - Hint: "Find `screen.clear` and change the color name"
   - Solution: show the exact line to change and what to change it to

2. **Make the basket bigger**
   - Task: "Make the basket wider"
   - Hint: "Find `basket_width` at the top and change the number"
   - Solution: show changing e.g. `basket_width = 100` → `basket_width = 160`

3. **Change the fruit speed**
   - Task: "Make the fruit fall faster"
   - Hint: "Find `fruit_speed` and use a bigger number"
   - Solution: show changing e.g. `fruit_speed = 3` → `fruit_speed = 6`

4. **Change the fruit color**
   - Task: "Make the fruit yellow instead of red"
   - Hint: "Find `fruit_color` and change it"
   - Solution: show changing the color value

5. **Make the basket faster**
   - Task: "Make the basket move faster when you press the arrow keys"
   - Hint: "Find `basket_speed`"
   - Solution: show the change

6. **Add a second fruit**
   - Task: "Add another fruit that also falls down"
   - Hint: "Copy the fruit variables and give them new names like `fruit2_x`. Then draw and move the second fruit the same way as the first one"
   - Solution: show the full set of additions — new variables, drawing in `draw()`, movement and collision in `update()`

## Important Notes

- All code in a SINGLE `game.py` file — no modules, no classes, no imports beyond pgzero
- Variable names should be descriptive: `basket_x`, `fruit_speed`, `score` — not abbreviated
- Comments in simple English, short sentences
- The tasks.html should work standalone — just open in browser, no server needed
- Don't add lives, game-over screens, or menus — keep it minimal for v1
- The game must run with `uv run pgzrun game.py` and nothing else
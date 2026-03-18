# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A collection of Python games for teaching a 9-year-old programming. Each game is in its own folder with a `game.py` and a `tasks.html`. The kid runs a game, then follows browser-based tasks to make small code changes.

**Target audience is a child whose first language is Hebrew.** All task instructions and in-game text must be provided in both Hebrew and English (Hebrew first, English below). Use very simple, short language in both.

## Tech Stack

- **Python 3.10** managed with **uv** (no global installs)
- **Pygame Zero** (`pgzero`) — beginner-friendly wrapper, no boilerplate
- **VS Code** as the editor

## Commands

```bash
# Install dependencies
uv sync

# Run a game (from project root)
uv run pgzrun catch_the_fruit/game.py
```

## Project Structure

```
python_learning_game/
├── pyproject.toml          # uv project config, pgzero dependency
├── README.md               # Setup instructions for parents
├── catch_the_fruit/        # Game: catch falling fruit with a basket
│   ├── game.py
│   └── tasks.html
├── paint_canvas/           # Game: click to draw dots (original tasks)
│   ├── game.py
│   └── tasks.html
├── paint_canvas_2/         # Game: same paint game, beginner-friendly tasks
│   ├── game.py
│   └── tasks.html
```

## Game Code Style

- No classes, no modules — flat top-level variables and functions only
- Descriptive variable names: `basket_width`, `fruit_color` — not abbreviated
- Short comments in simple English
- Target ~40-50 lines of well-commented code per game
- Only pgzero built-in drawing (colored shapes, no image assets)

## Task Design Principles

These are critical lessons learned from testing with the actual kid:

### Quantity and granularity
- Each game should have **15-20 tasks** — more is better than fewer
- Each task changes **one thing only** — never multi-step tasks
- Tasks must be extremely small and incremental

### Teach concepts, don't just give instructions
- Each task card should have a **"learn" box** (blue background) that explains the concept BEFORE asking the kid to do anything
- Explain what a variable is, what `=` means, why variables are useful — don't assume any prior knowledge

### The "variable = value" lesson
- A core concept to teach: using a variable name is **the same as** using the value directly
- Have tasks where the kid replaces a variable name with the actual value (e.g., replace `brush_size` with `20` in the code) to see it still works
- Then have them put the variable back and explain why variables are better (change in one place)

### Task phrasing
- Describe the **desired outcome**, not the exact steps — e.g., "I want the dots to be blue" rather than "Change brush_color to (0, 0, 255)"
- The kid should think about HOW to achieve the outcome
- The hint and "show me how" are there as fallbacks

### Progression
- Start with changing existing variable values (just change a number)
- Then trace where a variable is used in the code (understand the connection)
- Then replace a variable with its value and back (understand variable = value)
- Then create a new variable (write `name = value` from scratch)
- Then use the new variable in existing code
- Only then introduce new concepts (functions, lists, etc.)

### Structure of each task card
- **Title**: short name for the task
- **Learn box** (optional): blue box explaining the concept — use for new concepts only, not every task
- **Task text**: bold, describes desired outcome
- **Hint**: collapsible, gives a nudge without full answer
- **Show me how**: collapsible, shows exact code change with before/after

## Language

- All task instructions in `tasks.html` must be bilingual: **Hebrew first, then English**
- Code comments in `game.py` stay in English (code is always English)
- README.md stays in English (it's for the parent)

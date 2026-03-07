# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A collection of Python games for teaching a 9-year-old programming. Each game is in its own folder with a `game.py` and a `tasks.html`. The kid runs a game, then follows browser-based tasks to make small code changes.

**Target audience is a child — all in-game text and comments must use very simple, short English.**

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
├── catch_the_fruit/        # Game 1
│   ├── game.py
│   └── tasks.html
└── <next_game>/            # Each new game gets its own folder
    ├── game.py
    └── tasks.html
```

## Game Code Style

- No classes, no modules — flat top-level variables and functions only
- Descriptive variable names: `basket_width`, `fruit_color` — not abbreviated
- Short comments in simple English
- Target ~40-50 lines of well-commented code per game
- Only pgzero built-in drawing (colored shapes, no image assets)

## Task Design

- Each game should have 8-10 tasks (not fewer)
- Tasks should be progressive: start very easy, increase gradually
- Each task changes one thing only — no multi-step tasks
- Every task has a "Hint" and a "Show me how" with exact code
- The final task can be slightly harder but should still be a single clear change

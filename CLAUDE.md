# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A Python game project for teaching a 9-year-old programming. The kid opens the project in VS Code, runs a simple Pygame Zero game ("Catch the Falling Fruit"), and works through tasks in a browser that ask him to make small changes to the code. See `initial_plan.md` for the full build plan.

**Target audience is a child — all in-game text and comments must use very simple, short English.**

## Tech Stack

- **Python 3.10** managed with **uv** (no global installs)
- **Pygame Zero** (`pgzero`) — beginner-friendly wrapper, no boilerplate
- **VS Code** as the editor

## Commands

```bash
# Install dependencies
uv sync

# Run the game
uv run pgzrun game.py
```

## Architecture

The project is intentionally minimal — a single `game.py` file with no classes, no modules, no imports beyond pgzero. All game state lives in top-level variables with descriptive names (`basket_x`, `fruit_speed`, `score`). The pgzero functions `draw()` and `update()` drive the game loop.

A standalone `tasks.html` file (no dependencies, just open in browser) provides 6 progressive tasks for the kid to modify the game code.

## Code Style for game.py

- No classes, no modules — flat top-level variables and functions only
- Descriptive variable names: `basket_width`, `fruit_color` — not abbreviated
- Short comments in simple English
- Target ~40-50 lines of well-commented code
- Only pgzero built-in drawing (colored shapes, no image assets)

# Catch the Falling Fruit 🍎

A simple Python game for kids to learn programming. The kid plays the game, then follows tasks to change the code and see what happens.

## Setup (for parents)

### 1. Install uv

uv is a fast Python package manager. Install it by running this in Terminal:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

After installing, close and reopen your terminal so the `uv` command works.

For more details see: https://docs.astral.sh/uv/getting-started/installation/

### 2. Install the project

Open Terminal, go to the project folder, and run:

```bash
cd python_learning_game
uv sync
```

This installs Python and everything the game needs. You only need to do this once.

### 3. Run the game

```bash
uv run pgzrun game.py
```

A window will open with the game. Use the left and right arrow keys to move the basket and catch the fruit!

### 4. Start the tasks

1. Open `tasks.html` in a web browser (double-click the file)
2. Open `game.py` in VS Code
3. Follow the tasks one by one — change the code, save, and run the game again to see what happens!

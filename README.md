# Slitherlink Puzzle Generator

This is a lightweight Python prototype that generates Slitherlink-style puzzles and renders them with `matplotlib`.

> Note: this is not a finished Slitherlink game yet. The current code works by generating a valid loop and then hiding some of the numbers, but it does not guarantee the classic unique-solution Slitherlink puzzle.

## Wait, what is Slitherlink?

It is my favorite puzzle game ever! I wanted a fun and simple way to generate my own puzzles because I run out of Slitherlink to solve :)

Slitherlink is a loop puzzle where you draw a single continuous loop through a grid. Numbers in the cells tell you how many of the four edges around that cell are part of the loop. You can check out the rules [here.](https://en.wikipedia.org/wiki/Slitherlink)


## What is included

- `slitherlink.py`: the simple command-line launcher.
- `slitherlink_game/generator.py`: loop generation and clue selection logic.
- `slitherlink_game/renderer.py`: visual rendering of the puzzle and solution.
- `slitherlink_game/cli.py`: command-line interface for making puzzles.
- `tests/test_generator.py`: a simple generator smoke test.

## What this is

- A prototype for generating Slitherlink loop data.
- A way to render puzzles and show the solution.
- A starting point for building a real Slitherlink game.

## What this is not (yet)

- It does not yet guarantee exactly one unique solution.
- It does not contain a full solver or validator.
- It is not yet a polished puzzle generator with difficulty ratings.

## Features

- generates a valid Slitherlink loop on an `N x M` grid
- chooses a few clues to show in the grid
- renders the puzzle and optionally overlays the solution

## Quick start

1. Create a Python virtual environment:

```bash
python -m venv games
```

2. Activate it:

```powershell
games\Scripts\Activate.ps1
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the puzzle generator:

```bash
python slitherlink.py --rows 8 --cols 8 --clues 0.4
```

This will show the puzzle and then ask:

```text
Type 'solution' to show the solved loop, or press Enter to exit:
```

If you type `solution`, the solved loop is shown.

Show the solution immediately instead of waiting for input:

```bash
python slitherlink.py --rows 8 --cols 8 --clues 0.4 --solution
```

Save the puzzle image to a file:

```bash
python slitherlink.py --save puzzle.png
```

## Project structure

- `slitherlink.py` — CLI launcher
- `slitherlink_game/` — puzzle generator and renderer package
- `tests/` — simple unit test for generator behavior
- `requirements.txt` — Python dependencies
- `.gitignore` — files to exclude from Git

## Notes

This project is a quick, fun prototype. It generates valid loops, but it does not yet guarantee that every puzzle has a unique solution.

However, it definitely has potential to become a proper game, which I intend to do sometime in the future. Feel free to fork and work on it yourself!

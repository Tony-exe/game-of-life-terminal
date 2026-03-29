# Conway's Game of Life – Terminal ASCII Version

A minimal yet complete implementation of Conway's Game of Life, written in pure Python and rendered directly in the terminal using ASCII characters.

## 🎮 What is it?

This project simulates Conway's Game of Life, a classic cellular automaton where each cell on a grid evolves based on how many of its eight neighbors are alive:

- A live cell with 2 or 3 live neighbors survives.
- A live cell with fewer than 2 or more than 3 live neighbors dies.
- A dead cell with exactly 3 live neighbors becomes alive.

The animation runs in the terminal, drawing the grid frame‑by‑frame at about 30 FPS for a smooth visual effect.

## 🚀 How to run

1. Make sure you have Python 3 installed.
2. Clone this repository:
   ```bash
   git clone https://github.com/Tony-exe/game-of-life-terminal.git
   cd game-of-life-terminal
   ```
3. Run the script:
   ```bash
   python game_of_life.py
   ```
   Feel free to adjust the grid size `random_state(width, height)` and `time.sleep(1/30)` for different frame rates.

## 📦 Code structure

- `dead_state(width, height)`: Returns an empty grid of zeros.
- `random_state(width, height)`: Fills the grid with random 0/1 values.
- `check_around(board, y, x)`: Counts the number of alive neighbors around a given cell.
- `next_board_state(board_state)`: Computes the next generation based on Conway’s rules.
- `render(state)`: Prints the grid in the terminal using `█` for live cells and spaces for dead ones.
- `main()`: Runs the simulation loop, clearing the screen and rendering each frame.

## 🔧 Customization ideas

- Change the grid size in `main()` (e.g., `random_state(100, 40)`) for a different resolution.
- Adjust `time.sleep(1/30)` to change the FPS (`1/60` ≈ 60 FPS, `1/15` ≈ 15 FPS).
- Add ANSI colors or “rainbow” effects by modifying the `render` function (using escape codes like `\033[92m` for green).
- Turn the board into a torus (wrap‑around borders) by modifying the neighbor checks in `check_around()`.

## 📝 License

This project is MIT‑licensed. See the `LICENSE` file for details.

---

Enjoy watching emergent patterns evolve in your terminal!

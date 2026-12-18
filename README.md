# 2048 Puzzle Game

A Python implementation of the classic 2048 puzzle game, focusing on algorithmic problem-solving, grid-based gameplay, and clean code organization.

The project explores how a simple set of game rules can be translated into functional gameplay through data structures, tile movement algorithms, and game state management.

## Project Overview

2048 is a single-player puzzle game played on a 4×4 grid. The objective is to combine tiles with matching values until a tile with the value of 2048 is created.

This project recreates the core mechanics of the original game while exploring the programming logic behind tile movement, merging, and board updates.

## Features

- Grid-based gameplay on a 4×4 board
- Directional tile movement
- Tile merging and value calculation
- Random tile generation
- Dynamic board updates
- Game state management
- Game-over detection
- Python implementation of core puzzle mechanics

## Gameplay

The player moves numbered tiles across the board using the arrow keys. When two tiles with the same value collide during a move, they merge into a single tile with twice the original value.

After each valid move, a new tile appears on the board. The objective is to reach the 2048 tile before running out of available moves.

The game ends when no further moves or merges are possible.

## Controls

| Key | Action |
|---|---|
| Up Arrow | Move tiles up |
| Down Arrow | Move tiles down |
| Left Arrow | Move tiles left |
| Right Arrow | Move tiles right |

## Technical Implementation

### Grid Management

The game uses a grid-based data structure to represent the board and maintain the position and value of each tile.

### Movement and Merging

The movement logic processes tiles according to the selected direction, handles matching values, and updates the board while maintaining the rules of the game.

### Tile Generation

New numbered tiles are generated in available cells, introducing randomness and requiring the player to adapt their strategy throughout the game.

### Game State Management

The game evaluates the current board configuration to determine whether additional moves are possible and whether the game has reached its end condition.

## Technologies and Concepts

| Technology / Concept | Application |
|---|---|
| Python | Core game implementation |
| Data Structures | Grid representation and tile management |
| Algorithms | Directional movement and tile merging |
| Conditional Logic | Move validation and game-over detection |
| Software Design | Code organization and gameplay implementation |
| Randomization | New tile generation |

## Getting Started

Clone the repository:

```bash
git clone https://github.com/itsmarm0/2048-game.git
cd 2048-game
```

Navigate to the `Python/` directory and run the main game script using Python.

The English-language implementation is available in the `Python/` directory.

## Development Highlights

Developing this project provided practical experience in translating game rules into programming logic, managing dynamic data structures, and handling different gameplay scenarios.

The main technical challenge was implementing directional tile movement and merging while maintaining a consistent board state.

The project demonstrates fundamental skills in algorithm design, problem-solving, debugging, and gameplay programming.

## Future Improvements

- Score tracking and high-score persistence
- Animated tile movement and merging
- Improved graphical user interface
- Undo and restart functionality
- Configurable board sizes
- Automated tests for movement and merging algorithms
- AI-based solver using search algorithms

## Author

**Maryam Mohammadi**

[GitHub](https://github.com/itsmarm0)

---

An independent educational implementation inspired by the original 2048 game created by Gabriele Cirulli.

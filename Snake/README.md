# Snake Game

A highly polished, classic Snake game engineered in Python using the Pygame library. This project features dynamic level maps, procedural UI rendering, custom obstacle generation, local high score tracking, and smooth responsive controls, structured with clean object-oriented design patterns.

Developed by [infiniteideas1](https://github.com/infiniteideas1).

---

## 🎮 Features

- **Procedural UI rendering**: Sleek dark-neon HUD and layout elements drawn dynamically, removing the need for static background assets.
- **Dynamic Level Architecture**: Multiple distinct worlds/levels that transition smoothly based on the player's score, introducing complex obstacle configurations.
- **Enhanced Game Loop**: Custom state management for menus, game state, pausing, speed-boost engagement, and animated game-over sequences.
- **Robust Collision System**: High-accuracy rect-based collision handling between the snake, food, walls, and blockades.
- **Local Leaderboard**: Automatic high-score persistence with interactive name registry windows powered by Tkinter.
- **Responsive Controls**: Fully supports keyboard layout controls alongside an interactive screen button layout.

---

## 🛠️ Architecture & Tech Stack

This project is built using:
- **Python 3**
- **Pygame** — For graphics, audio mixer, and game loop orchestration.
- **Tkinter** — For lightweight interactive desktop dialogs.

### File Structure
- `main.py`: The orchestrator containing the core game loop, state handling, button UI renderer, and game initialization.
- [Snake.py](file:///Users/karis/Downloads/Snake-master/Snake.py): Encapsulates snake physics, movement vectors, segment history tracking, wrapping boundary logic, and death detection.
- [Food.py](file:///Users/karis/Downloads/Snake-master/Food.py): Manages random food spawning algorithms ensuring food does not overlap with blockers.
- [Block.py](file:///Users/karis/Downloads/Snake-master/Block.py): Defines static/dynamic obstacle parameters and drawing routines.
- [World.py](file:///Users/karis/Downloads/Snake-master/World.py): Layout mapping coordinator defining level configurations and block collections.

---

## 🚀 Getting Started

### Prerequisites
- Python 3.x installed on your machine.

### Installation & Execution
1. Clone the repository:
   ```bash
   git clone https://github.com/infiniteideas1/Snake.git
   cd Snake
   ```
2. Set up a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the game:
   ```bash
   python main.py
   ```

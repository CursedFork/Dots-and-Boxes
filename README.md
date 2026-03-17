# Dots-and-Boxes

Math Dots & Boxes is a two-player educational desktop game built with Python and Tkinter.  
The project combines the classic *Dots and Boxes* strategy game with multiplication practice, encouraging players to solve math problems in order to make moves on the board.

Players roll a die, calculate a multiplication product, and then claim edges associated with that result. The game reinforces multiplication skills while maintaining the competitive strategy of traditional Dots and Boxes.

---

## Features

- Two-player gameplay
- Custom player names
- Multiple board configurations
- Coin flip to determine the starting player
- Interactive graphical interface built with Tkinter
- Multiplication-based gameplay mechanic
- Score tracking
- Visual feedback for valid moves
- Hover highlighting for edges
- Automatic win detection
- Restart option returning to the main menu

---

## Gameplay Overview

1. Players enter their names and select a board configuration.
2. A coin flip determines which player goes first.
3. On a player's turn:
   - The player rolls a 10-sided die.
   - They calculate the product of the roll with one of the board multipliers.
   - They submit the product as their answer.
4. If the answer is correct:
   - Valid boxes matching the product are highlighted.
   - The player may place an edge connected to one of those boxes.
5. Completing a box earns a point and allows the player to take another turn.
6. If no box is completed, the turn passes to the other player.
7. When all edges are filled, the player with the most completed boxes wins.

---

## Board Configurations

The game supports multiple multiplication sets that influence the board values:

| Board Option | Multipliers Used |
|---------------|------------------|
| 4x8 | 4 and 8 |
| 3x9 | 3 and 9 |
| 3x6 | 3 and 6 |
| 5x10 | 5 and 10 |

Each box on the board contains a number that corresponds to a possible product of the die roll and one of the multipliers.

---

## Requirements

- Python 3.8 or newer
- Tkinter (included with most standard Python installations)

No external dependencies are required.

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/math-dots-boxes.git
cd math-dots-boxes

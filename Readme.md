# Tic Tac Toe - Python Game

![Tic Tac Toe](assets/icon.png) 

A fun and interactive Tic Tac Toe game built with Python and Tkinter.  
Supports **Player vs Player** and **Player vs Bot** modes with multiple difficulty levels. Includes sound effects and score tracking.

---

## Features

- Play against a friend (**PvP**) or AI bot (**Easy, Medium, Hard** difficulty)
- Multi-round games with overall winner calculation
- Sound effects for moves, wins, draws, and UI interactions
- Scoreboard saved in `records.json` with timestamped games
- Clean and simple GUI built with Tkinter

---

## Folder Structure
```
tic_tac_toe/
│
├── main.py
├── records.json
├── assets/
│ └── sounds/
│ ├── applause.mp3
│ ├── background.mp3
│ └── ...
├── gui/
├── logic/
├── utils/
└── README.md
```


---

## Installation

You can install the game on Windows using the provided installer.

### Steps:

1. Download the latest installer `.exe` from the [Releases](https://github.com/kus0023/tic-tac-toe-gui-python-tkinter/releases) page.
2. Run the installer (`tic-tac-toe-by-KUS.exe`) ([Download](https://github.com/kus0023/tic-tac-toe-gui-python-tkinter/releases/download/untagged-1b7219a85696365ff416/tic-tac-toe-by-KUS.exe)).
3. Follow the installer prompts:
   - Choose installation folder (default is `C:\Program Files\Tic Tac Toe`)
   - Optionally create a desktop shortcut
4. After installation, launch the game from the Start Menu or Desktop icon.

---

## How to Play

1. **New Game** → Enter Player names and choose symbols.
2. **Rounds** → Set the number of rounds (minimum 1).
3. **Play vs Bot** → Enable bot mode and select difficulty.
4. **Play vs Human** → Standard two-player mode.
5. **Game Board** → Click cells to place your symbol. Bot moves automatically if enabled.
6. **Scoreboard** → Tracks round winners and overall game winner.

---

## Development

If you want to run or modify the project:

1. Clone the repository:
   ```bash
   git clone https://github.com/kus0023/tic-tac-toe-gui-python-tkinter.git
   ```
2. Navigate to the project directory:

    ```bash
    cd tic_tac_toe
    ```

3. Install dependencies:

    ```
    pip install -r requirements.txt
    ```

4. Run the game:
    ```
    python main.py
    ```

5. Contributing

    Contributions are welcome!

    - Fork the repository

    - Create a new branch (feature-name)

    - Commit your changes and push

    - Open a Pull Request
   

## License

This project is licensed under the MIT License. See [LICENSE](assets/license.txt)
 for details.

## Contact

Kumar Utsav Singh

GitHub: https://github.com/kus0023

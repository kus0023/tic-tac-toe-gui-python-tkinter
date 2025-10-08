import tkinter as tk
from logic.game_logic import TicTacToe
from logic.utils import save_result
from logic.bot_logic import BotPlayer
from utils.sound_button import SoundButton
from utils.sound_manager import play_sound
from utils.message_box import custom_popup

class GameBoard(tk.Frame):
    def __init__(self, master, app, players, rounds=1, mode="pvp", bot_difficulty="Easy"):
        super().__init__(master)
        self.app = app
        self.players = players
        self.total_rounds = rounds
        self.current_round = 1
        self.mode = mode
        self.round_records = None
        self.pack(expand=True, fill="both")

        self.game = TicTacToe()
        self.current_idx = 0
        self.bot = None
        if self.mode == "bot":
            bot_symbol = players[1]['symbol']
            self.bot = BotPlayer(bot_symbol, difficulty=bot_difficulty)

        # Header
        self.header_label = tk.Label(
            self, text=self.get_header_text(), font=("Helvetica", 12)
        )
        self.header_label.pack(pady=8)

        # Status
        self.status_var = tk.StringVar()
        self.update_status()
        tk.Label(self, textvariable=self.status_var, font=("Helvetica", 12)).pack(pady=6)

        # Board
        board_frame = tk.Frame(self)
        board_frame.pack(pady=10)
        self.buttons = [[None]*3 for _ in range(3)]
        for r in range(3):
            for c in range(3):
                btn = tk.Button(
                    board_frame, text="", width=6, height=3, font=("Helvetica", 20),
                    command=lambda r=r, c=c: self.on_cell_click(r, c)
                )
                btn.grid(row=r, column=c, padx=4, pady=4)
                self.buttons[r][c] = btn

        # Controls
        ctrl = tk.Frame(self)
        ctrl.pack(pady=12)
        SoundButton(ctrl, text="Back to Menu", width=12, command=self.back_to_menu).grid(row=0, column=0, padx=6)

        # If bot starts first
        if self.mode == "bot" and self.players[self.current_idx]['name'].startswith("Bot"):
            self.after(600, self.bot_move)

    # ------------------------------
    # Game Logic & AI
    # ------------------------------
    def get_header_text(self):
        return f"Round {self.current_round}/{self.total_rounds} | {self.players[0]['name']} ({self.players[0]['symbol']}) vs {self.players[1]['name']} ({self.players[1]['symbol']})"

    def update_status(self):
        current = self.players[self.current_idx]
        self.status_var.set(f"{current['name']}'s turn ({current['symbol']})")

    def on_cell_click(self, row, col):
        play_sound("assets/sounds/cell-click.mp3")
        if self.mode == "bot" and self.players[self.current_idx]['name'].startswith("Bot"):
            return

        player = self.players[self.current_idx]
        if not self.game.make_move(row, col, player['symbol']):
            return

        self.buttons[row][col].config(text=player['symbol'], state="disabled")
        self.after(100, self.check_state)

    def bot_move(self):
        if not self.bot:
            return

        move = self.bot.get_move(self.game.board, self.players[self.current_idx]['symbol'], self.players[0]['symbol'])
        if not move:
            return

        r, c = move
        self.game.make_move(r, c, self.bot.symbol)
        self.buttons[r][c].config(text=self.bot.symbol, state="disabled")
        play_sound("assets/sounds/cell-click.mp3")
        self.after(300, self.check_state)

    def check_state(self):
        winner_symbol = self.game.check_winner()
        if winner_symbol:
            if winner_symbol == "DRAW":
                winner_name = "Draw"
                message = "It's a draw!"
                play_sound("assets/sounds/draw.mp3")
            else:
                winner_player = next(p for p in self.players if p['symbol'] == winner_symbol)
                winner_name = winner_player['name']
                message = f"{winner_name} wins!"
                play_sound("assets/sounds/win.mp3")

            self.round_records = save_result(
                self.players[0], self.players[1], winner_name, winner_symbol,
                self.game.get_moves(), rounds=self.total_rounds,
                round_idx=self.current_round, existing_record=self.round_records
            )

            custom_popup(self, f"Round {self.current_round} Over", message)

            if self.current_round < self.total_rounds:
                self.current_round += 1
                self.reset_board_for_next_round()
            else:
                overall = self.calculate_overall_winner()
                custom_popup(self, "Game Over", f"All rounds finished!\nOverall Winner: {overall}")
                self.back_to_menu()
        else:
            self.current_idx = 1 - self.current_idx
            self.update_status()
            if self.mode == "bot" and self.players[self.current_idx]['name'].startswith("Bot"):
                self.after(600, self.bot_move)

    def reset_board_for_next_round(self):
        self.game.reset()
        self.current_idx = 0
        for r in range(3):
            for c in range(3):
                self.buttons[r][c].config(text="", state="normal")
        self.header_label.config(text=self.get_header_text())
        self.update_status()
        if self.mode == "bot" and self.players[self.current_idx]['name'].startswith("Bot"):
            self.after(600, self.bot_move)

    def calculate_overall_winner(self):
        scores = {self.players[0]['name']: 0, self.players[1]['name']: 0, "Draw": 0}
        for r in self.round_records["round_results"]:
            winner = r.get("winner_name", "Draw")
            scores[winner] = scores.get(winner, 0) + 1
        if scores[self.players[0]['name']] > scores[self.players[1]['name']]:
            return self.players[0]['name']
        elif scores[self.players[1]['name']] > scores[self.players[0]['name']]:
            return self.players[1]['name']
        else:
            return "Draw"

    def back_to_menu(self):
        self.destroy()
        self.app.show_menu()

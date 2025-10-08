import tkinter as tk
from tkinter import messagebox
from utils.sound_button import SoundButton
from utils.sound_optionmenu import SoundOptionMenu

class NewGameScreen(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master)
        self.app = app
        self.pack(expand=True, fill="both")

        tk.Label(self, text="New Game", font=("Helvetica", 20)).pack(pady=10)

        form = tk.Frame(self)
        form.pack(pady=10)

        # Player 1
        tk.Label(form, text="Player 1 Name:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.p1_name = tk.Entry(form)
        self.p1_name.insert(0, "Player 1")
        self.p1_name.grid(row=0, column=1, padx=5, pady=5)
        tk.Label(form, text="Symbol:").grid(row=0, column=2, padx=5)
        self.p1_symbol_var = tk.StringVar(value="X")
        SoundOptionMenu(form, self.p1_symbol_var, "X", "X", "O").grid(row=0, column=3, padx=5)

        # Player 2
        tk.Label(form, text="Player 2 Name:").grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.p2_name = tk.Entry(form)
        self.p2_name.insert(0, "Player 2")
        self.p2_name.grid(row=1, column=1, padx=5, pady=5)
        tk.Label(form, text="Symbol:").grid(row=1, column=2, padx=5)
        self.p2_symbol_var = tk.StringVar(value="O")
        SoundOptionMenu(form, self.p2_symbol_var, "O", "X", "O").grid(row=1, column=3, padx=5)

        # Rounds
        tk.Label(form, text="Rounds:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.rounds_entry = tk.Entry(form)
        self.rounds_entry.insert(0, "1")
        self.rounds_entry.grid(row=2, column=1, padx=5, pady=5)

        # Bot difficulty frame (hidden by default)
        self.bot_frame = tk.Frame(form)
        tk.Label(self.bot_frame, text="Bot Difficulty:").grid(row=0, column=0, padx=5, pady=5)
        self.bot_difficulty_var = tk.StringVar(value="Easy")
        SoundOptionMenu(self.bot_frame, self.bot_difficulty_var, "Easy", "Easy", "Medium", "Hard").grid(row=0, column=1, padx=5, pady=5)
        self.bot_frame.grid(row=3, column=0, columnspan=4)
        self.bot_frame.grid_remove()

        # Buttons
        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=12)
        SoundButton(btn_frame, text="Start Game", width=12, command=self.start_game).grid(row=0, column=0, padx=8)
        SoundButton(btn_frame, text="Back to Menu", width=12, command=self.back_to_menu).grid(row=0, column=1, padx=8)
        SoundButton(btn_frame, text="Play vs Bot", width=12, command=self.enable_bot_mode).grid(row=1, column=0, padx=8)
        SoundButton(btn_frame, text="Play vs Human", width=12, command=self.disable_bot_mode).grid(row=1, column=1, padx=8)

    def enable_bot_mode(self):
        self.p2_name.delete(0, tk.END)
        self.p2_name.insert(0, "Bot")
        self.p2_name.config(state="disabled")
        self.bot_frame.grid()  # show difficulty selector

    def disable_bot_mode(self):
        self.p2_name.config(state="normal")        
        self.p2_name.delete(0, tk.END)
        self.p2_name.insert(0, "Player 2")
        self.bot_frame.grid_remove()  # Hide difficulty selector

    def back_to_menu(self):
        self.destroy()
        self.app.show_menu()

    def start_game(self):
        name1 = self.p1_name.get().strip()
        name2 = self.p2_name.get().strip()
        sym1 = self.p1_symbol_var.get().strip()
        sym2 = self.p2_symbol_var.get().strip()

        try:
            rounds = max(1, int(self.rounds_entry.get()))
        except Exception:
            rounds = 1

        if not name1:
            messagebox.showerror("Error", "Please enter Player 1 name.")
            return
        if not name2:
            messagebox.showerror("Error", "Please enter Player 2 name.")
            return
        if sym1 == sym2:
            messagebox.showerror("Error", "Players cannot use the same symbol.")
            return

        player1 = {"name": name1, "symbol": sym1}
        player2 = {"name": name2, "symbol": sym2}

        mode = "bot" if name2.startswith("Bot") else "pvp"
        bot_difficulty = self.bot_difficulty_var.get() if mode == "bot" else None
        if mode == "bot":
            player2["name"] = f"Bot ({bot_difficulty})"

        self.destroy()
        self.app.start_game(player1, player2, rounds, mode=mode, bot_difficulty=bot_difficulty)

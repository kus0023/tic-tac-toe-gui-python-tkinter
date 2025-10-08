from datetime import datetime
import tkinter as tk
from tkinter import scrolledtext
from logic.utils import load_records
from utils.sound_button import SoundButton

class Scoreboard(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master)
        self.app = app
        self.pack(expand=True, fill="both")

        tk.Label(self, text="Scoreboard", font=("Helvetica", 20)).pack(pady=10)

        # Fixed-size scrollable frame
        container = tk.Frame(self)
        container.pack(pady=5, padx=10)

        self.canvas = tk.Canvas(container, width=780, height=200)  # fixed size
        self.scrollbar = tk.Scrollbar(container, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.scrollbar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=False)

        # Inner frame where game entries will be packed
        self.games_frame = tk.Frame(self.canvas)
        self.canvas.create_window((0,0), window=self.games_frame, anchor="nw")

        # Update scroll region automatically
        self.games_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))

        # After creating canvas
        ## for mouse scroll logic starts
        def _on_mousewheel(event):
            # For Windows / MacOS
            self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")

        # Windows and Mac
        self.canvas.bind_all("<MouseWheel>", _on_mousewheel)

        ## mouse scroll logic ends

        # Scrollable moves area
        self.moves_area = scrolledtext.ScrolledText(self, height=5, font=("Helvetica", 10))
        self.moves_area.pack(pady=10)
        self.moves_area.config(state="disabled")

        # Back to menu button
        SoundButton(self, text="Back to Menu", width=20, command=self.back_to_menu).pack(pady=10)

        # Track currently highlighted round button
        self.selected_round_btn = None

        self.show_records()

    def show_records(self):
        records = load_records()
        if not records:
            tk.Label(self.games_frame, text="No records found.").pack()
            return

        self.canvas.update_idletasks()
        wrap_len = self.canvas.winfo_width() - 20  # margin

        for i, game in enumerate(records, start=1):
            frame = tk.Frame(self.games_frame, bd=1, relief="solid", padx=5, pady=5)
            frame.pack(fill="x", pady=3)

            p1 = game.get("player1", {}).get("name", "P1")
            s1 = game.get("player1", {}).get("symbol", "?")
            p2 = game.get("player2", {}).get("name", "P2")
            s2 = game.get("player2", {}).get("symbol", "?")
            winner = game.get("overall_winner", "N/A")
            total_rounds = game.get("rounds", 1)
            ts = game.get("timestamp", "Unknown")
            formated_ts = "Unknown"
            if ts != "UNKNOWN":
                formated_ts = datetime.fromisoformat(ts).strftime("%d-%b-%Y %H:%M")

            # Header label with dynamic wrap
            tk.Label(frame,
                     text=f"Game {i} | {formated_ts} | Rounds: {total_rounds} | {p1} ({s1}) vs {p2} ({s2}) | Winner: {winner}",
                     font=("Helvetica", 10),
                     wraplength=wrap_len,
                     justify="left").pack(anchor="w")

            # Round buttons
            btn_frame = tk.Frame(frame)
            btn_frame.pack(anchor="w", pady=2)
            for j, r in enumerate(game.get("round_results", []), start=1):
                moves = r.get("moves", [])
                winner = r.get("winner_name", "Draw")

                btn = SoundButton(btn_frame, text=f"Round {j}")
                btn.pack(side="left", padx=2)

                # Bind command using default arguments to capture current btn, moves, winner, rnd
                btn.config(command=lambda b=btn, m=moves, w=winner, rnd=j: self.show_round_moves(m, w, rnd, b))

    def show_round_moves(self, moves, winner, round_number, button):
        # Remove highlight from previously selected button
        if self.selected_round_btn:
            self.selected_round_btn.config(bg="SystemButtonFace", relief="raised")

        # Highlight current button
        button.config(bg="lightblue", relief="sunken")
        self.selected_round_btn = button

        # Show moves in the moves_area
        self.moves_area.config(state="normal")
        self.moves_area.delete(1.0, tk.END)
        self.moves_area.insert(tk.END, f"Round {round_number} Winner: {winner}\n")
        self.moves_area.insert(tk.END, "Moves:\n")
        if moves:
            self.moves_area.insert(tk.END, ', '.join([f"({r},{c},{sym})" for r,c,sym in moves]))
        else:
            self.moves_area.insert(tk.END, "No moves recorded.")
        self.moves_area.config(state="disabled")

    def back_to_menu(self):
        self.destroy()
        self.app.show_menu()

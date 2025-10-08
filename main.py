# main.py
import tkinter as tk
from gui.menu import MenuScreen
from gui.new_game import NewGameScreen
from gui.board import GameBoard
from utils.sound_manager import play_music_loop

class App:
    def __init__(self, root):
        self.root = root
        root.title("Tic Tac Toe")
        root.geometry("420x480")
        root.resizable(False, False)

        self.current_screen = None
        self.players = None   # will hold tuple of player dicts: ({'name':..,'symbol':..}, {...})
        self.rounds = 1

        self.show_menu()

    def switch_screen(self, screen_class, **kwargs):
        # destroy previous screen and show new
        if self.current_screen is not None:
            self.current_screen.destroy()
        self.current_screen = screen_class(self.root, self, **kwargs)
        self.current_screen.pack(expand=True, fill="both")

    def show_menu(self):
        self.switch_screen(MenuScreen)

    def show_new_game(self):
        self.switch_screen(NewGameScreen)

    def start_game(self, player1, player2, rounds=1, mode="pvp", bot_difficulty="Easy"):
        # Destroy current frame if exists
        if hasattr(self, 'current_frame') and self.current_frame:
            self.current_frame.destroy()
        
        # Create game board with bot if needed
        self.current_frame = GameBoard(self.root, self, [player1, player2], rounds=rounds, mode=mode, bot_difficulty=bot_difficulty)

def main():
    root = tk.Tk()
    app = App(root)
    play_music_loop("assets/sounds/background.mp3", volume=1)
    root.mainloop()

if __name__ == "__main__":
    main()

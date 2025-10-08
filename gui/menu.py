# gui/menu.py
import tkinter as tk

from gui.settings import SettingsScreen
from gui.scoreboard import Scoreboard
from utils.sound_button import SoundButton
from utils.sound_manager import stop_music

class MenuScreen(tk.Frame):
    def __init__(self, master, controller):
        super().__init__(master)
        self.controller = controller

        self.title = tk.Label(self, text="Tic Tac Toe", font=("Helvetica", 28))
        self.title.pack(pady=30)

        self.new_game_btn = SoundButton(self, text="New Game", width=20, height=2,
                                      command=self.controller.show_new_game)
        self.new_game_btn.pack(pady=10)

        self.settings_btn = SoundButton(self, text="Settings", width=20, height=2,
                                     command=self.show_settings)
        self.settings_btn.pack(pady=10)

        self.scoreboard_btn = SoundButton(self, text="Scoreboard", width=20, height=2,
                                     command=self.show_scoreboard)
        self.scoreboard_btn.pack(pady=10)

        self.exit_btn = SoundButton(self, text="Exit", width=20, height=2,
                                  command=self.exit_botton_click)
        self.exit_btn.pack(pady=10)

    def show_settings(self):
        # placeholder for future settings
        SettingsScreen(self)

    def show_scoreboard(self):
            self.destroy()  # remove current frame
            self.controller.switch_screen(Scoreboard)
    
    def exit_botton_click(self):
         stop_music()
         self.master.quit()
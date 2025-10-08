import tkinter as tk

from utils.sound_button import SoundButton
from utils.sound_manager import get_volume, set_volume

class SettingsScreen(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Options")
        
        self.geometry("300x200")
        self.resizable(False, False)

        tk.Label(self, text="Options", font=("Helvetica", 18, "bold")).pack(pady=10)

        # Volume control
        tk.Label(self, text="Music Volume", font=("Helvetica", 12)).pack(pady=(10, 5))
        volume_slider = tk.Scale(
            self,
            from_=0,
            to=100,
            orient="horizontal",
            length=200,
            command=lambda val: set_volume(float(val) / 100)
        )
        volume_slider.set(get_volume() * 100)
        volume_slider.pack(pady=5)

        # Close button
        SoundButton(self, text="Close", command=self.destroy).pack(pady=15)

        

import tkinter as tk
from utils.sound_manager import play_sound


class SoundOptionMenu(tk.OptionMenu):
    """Custom OptionMenu with sound and styling."""
    def __init__(self, master, variable, default, *options, sound_path="assets/sounds/mouse-click.mp3", **kwargs):
        # Play sound on open and selection
        self.sound_path = sound_path
        self.var = variable

        # Create menu first
        super().__init__(master, variable, default, *options, **kwargs)

        # Bind selection sound
        self["menu"].config(postcommand=lambda: play_sound(self.sound_path))

        # Style tweaks (optional)
        self.config(
            font=("Helvetica", 11),
            bg="#f0f0f0",
            fg="#333333",
            highlightthickness=1,
            relief="raised",
            borderwidth=2,
            width=5
        )

        # Whenever value changes → play sound
        self.var.trace_add("write", self._on_change)

    def _on_change(self, *args):
        play_sound(self.sound_path)

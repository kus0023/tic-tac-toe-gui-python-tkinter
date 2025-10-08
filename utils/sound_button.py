import tkinter as tk

from utils.sound_manager import play_sound

class SoundButton(tk.Button):
    """A Button that plays a sound when clicked."""
    def __init__(self, master=None, sound_path="assets/sounds/mouse-click.mp3", **kwargs):
        super().__init__(master, **kwargs)
        self.sound_path = sound_path
        # Wrap the original command to include the sound
        original_cmd = kwargs.get("command")
        if original_cmd:
            self.configure(command=lambda: self._with_sound(original_cmd))
        else:
            self.configure(command=lambda: play_sound(self.sound_path))

    def _with_sound(self, cmd):
        play_sound(self.sound_path)
        cmd()

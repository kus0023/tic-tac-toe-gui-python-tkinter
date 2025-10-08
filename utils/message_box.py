import tkinter as tk

from utils.sound_button import SoundButton

def custom_popup(parent, title, message, ask=False):
    """Silent popup without system beep. 
       If ask=True, returns True for 'Yes', False for 'No'."""
    popup = tk.Toplevel(parent)
    popup.title(title)
    popup.resizable(False, False)
    popup.transient(parent)  # stay on top of parent
    popup.grab_set()         # modal window
    popup.minsize(300, 100)

    label = tk.Label(popup, text=message, font=("Helvetica", 13), padx=20, pady=15, justify="center")
    label.pack()

    result = tk.BooleanVar(value=False)

    def on_yes():
        result.set(True)
        popup.destroy()

    def on_no():
        result.set(False)
        popup.destroy()

    if ask:
        btn_frame = tk.Frame(popup)
        btn_frame.pack(pady=10)
        SoundButton(btn_frame, text="Yes", width=10, command=on_yes).grid(row=0, column=0, padx=5)
        SoundButton(btn_frame, text="No", width=10, command=on_no).grid(row=0, column=1, padx=5)
    else:
        SoundButton(popup, text="OK", width=10, command=popup.destroy).pack(pady=10)

    # Center the popup
    popup.update_idletasks()
    x = (popup.winfo_screenwidth() - popup.winfo_reqwidth()) // 2
    y = (popup.winfo_screenheight() - popup.winfo_reqheight()) // 2
    popup.geometry(f"+{x}+{y}")

    popup.wait_window()
    return result.get() if ask else None

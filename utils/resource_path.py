# utils/resource_path.py
import sys
import os

def resource_path(relative_path):
    """Get absolute path for bundled resources (PyInstaller) or local files."""
    try:
        base_path = sys._MEIPASS  # PyInstaller temp folder
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

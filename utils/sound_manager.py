import pygame

from utils import resource_path as rp

pygame.mixer.init()
current_volume = 1

def play_sound(file : str):
    sound = pygame.mixer.Sound(rp.resource_path(file))
    sound.play()


def play_music_loop(path: str, volume: float = current_volume, loop = True):
    """Plays background music in loop using pygame."""
    pygame.mixer.music.load(rp.resource_path(path))
    pygame.mixer.music.set_volume(volume)
    pygame.mixer.music.play(-1 if loop else 0)

def set_volume(volume):
    """Set background music volume (0.0 - 1.0)."""
    global current_volume
    current_volume = volume
    pygame.mixer.music.set_volume(current_volume)

def get_volume():
    return current_volume

def stop_music():
    """Stops the background music."""
    pygame.mixer.music.stop()
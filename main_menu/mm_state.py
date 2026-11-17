from dataclasses import dataclass


@dataclass
class Menu:
    start_game = False
    quit_game = False
    settings = False
    selected: int = 0
    FIELDS = ["start_game", "quit_game", "settings"]

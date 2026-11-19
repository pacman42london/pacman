from enum import Enum
from typing import Sequence


class ProgramMenu(Enum):
    PLAY = "Play"
    QUIT = "Quit"

class GameMenu(Enum):
    RESUME = "Resume"
    BACK_TO_MENU = "Back to menu"
    QUIT_GAME = "Quit"

class Menu:
    def __init__(self, fields: Sequence[Enum]) -> None:
        self.fields = fields
        self.selected = 0

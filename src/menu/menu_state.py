from enum import Enum
from typing import Sequence


class ProgramMenu(Enum):
    PLAY = "Play"
    QUIT = "Quit"
    SETTINGS = "Settings"


class SettingsMenu(Enum):
    CHEAT_MODE = "Cheat Mode"
    RETURN = "Return"


class GameMenu(Enum):
    RESUME = "Resume"
    BACK_TO_MENU = "Back to menu"
    QUIT_GAME = "Quit"


class MenuSignal(Enum):
    WINDOW_CLOSED = "window_closed"


class Menu:
    def __init__(self, fields: Sequence[Enum]) -> None:
        self.fields = fields
        self.selected = 0

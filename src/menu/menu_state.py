from enum import Enum
from typing import Sequence


class ProgramMenu(Enum):
    PLAY = "Play"
    QUIT = "Quit"
    HISCORES = "Highscores"
    SETTINGS = "Settings"


class SettingsMenu(Enum):
    CHEAT_MODE = "Cheat Mode"
    COLOUR_THEME = "Colour Theme"
    RETURN = "Return"


class ThemeMenu(Enum):
    DARK_THEME = "Dark Theme"
    LIGHT_THEME = "Light Theme"
    GREYSCALE = "Greyscale Theme"
    RETURN = "Return"


class GameMenu(Enum):
    RESUME = "Resume"
    BACK_TO_MENU = "Back to menu"
    QUIT_GAME = "Quit"


class MenuSignal(Enum):
    WINDOW_CLOSED = "window_closed"


class MenuLabels(Enum):
    ProgramMenu = "Main Menu"
    SettingsMenu = "Settings"
    ThemeMenu = "Colour Theme"
    GameMenu = ""


class Menu:
    def __init__(self, fields: Sequence[Enum]) -> None:
        self.fields = fields
        self.title = ""
        self.selected = 0

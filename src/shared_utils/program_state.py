from enum import Enum


class ProgramState(Enum):
    MAIN_MENU = "main_menu"
    GAME = "game"
    HIGH_SCORES = "high_scores"
    QUIT = "quit"
    CHEAT_MODE = "cheat_mode"
    SETTINGS = "settings"
    COLOUR_THEME = "colour_theme"


class ThemeState(Enum):
    DARK_THEME = "dark"
    LIGHT_THEME = "light"
    GREYSCALE = "greyscale"

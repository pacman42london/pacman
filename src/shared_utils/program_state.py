from enum import Enum


class ProgramState(Enum):
    """
    Defines the possible states of the ProgramController.

    These are the highest level program states.
    """

    TITLE_SCREEN = "title_screen"
    MAIN_MENU = "main_menu"
    GAME = "game"
    HIGH_SCORES = "high_scores"
    QUIT = "quit"
    CHEAT_MODE = "cheat_mode"
    SETTINGS = "settings"
    COLOUR_THEME = "colour_theme"

from enum import Enum
from typing import Sequence
from shared_utils import (ProgramState,
                          DARK_THEME,
                          LIGHT_THEME,
                          GREYSCALE,
                          DisplayOptions)
from game.game_utils import GameState


class ProgramMenu(Enum):
    """Fields of the main menu, with their display text."""
    PLAY = "Play"
    QUIT = "Quit"
    HISCORES = "Highscores"
    SETTINGS = "Settings"


class SettingsMenu(Enum):
    """Fields of the settings menu, with their display text."""
    CHEAT_MODE = "Cheat Mode"
    COLOUR_THEME = "Colour Theme"
    RETURN = "Return"


class ThemeMenu(Enum):
    """Fields of the theme menu, with their display text."""
    DARK_THEME = "Dark Theme"
    LIGHT_THEME = "Light Theme"
    GREYSCALE = "Greyscale Theme"
    RETURN = "Return"


class GameMenu(Enum):
    """Fields of the in-game menu, with their display text."""
    RESUME = "Resume"
    BACK_TO_MENU = "Return to main menu"
    QUIT_GAME = "Quit"


class MenuSignal(Enum):
    """Event a menu can report that are not one of its fields"""
    WINDOW_CLOSED = "window_closed"


class MenuLabels(Enum):
    """Titles of the menus.

    Each member is named after the enum class holding that menu's
    fields, so a menu's title can be looked up from its fields.
    """
    ProgramMenu = "MAIN MENU"
    SettingsMenu = "SETTINGS"
    ThemeMenu = "COLOUR THEME"
    GameMenu = "PAUSE MENU"


class Menu:
    """State of a menu: its fields, title and current selection.

    ATTRIBUTES:
        - fields: Options of the menu, in display order.
        - title: Heading shown above the fields.
        - selected: Index of the currently highlighted field.
    """
    def __init__(self, fields: Sequence[Enum]) -> None:
        self.fields = fields
        self.title = ""
        self.selected = 0


# Main menu fields mapped to the program state they lead to.
MAIN_MENU_OPTIONS: dict[Enum, ProgramState] = {
    ProgramMenu.PLAY: ProgramState.GAME,
    ProgramMenu.HISCORES: ProgramState.HIGH_SCORES,
    ProgramMenu.SETTINGS: ProgramState.SETTINGS,
    ProgramMenu.QUIT: ProgramState.QUIT,
    MenuSignal.WINDOW_CLOSED: ProgramState.QUIT,
}


# Settings menu fields mapped to the program state they lead to.
SETTINGS_OPTIONS: dict[Enum, ProgramState] = {
    SettingsMenu.CHEAT_MODE: ProgramState.CHEAT_MODE,
    SettingsMenu.COLOUR_THEME: ProgramState.COLOUR_THEME,
    SettingsMenu.RETURN: ProgramState.MAIN_MENU,
    MenuSignal.WINDOW_CLOSED: ProgramState.QUIT,
}


# Theme menu fields mapped to the display options they apply,
# or to the state to return to.
THEME_OPTIONS: dict[Enum, DisplayOptions | ProgramState] = {
    ThemeMenu.DARK_THEME: DARK_THEME,
    ThemeMenu.LIGHT_THEME: LIGHT_THEME,
    ThemeMenu.GREYSCALE: GREYSCALE,
    ThemeMenu.RETURN: ProgramState.SETTINGS,
    MenuSignal.WINDOW_CLOSED: ProgramState.QUIT,
}


# Pause menu fields mapped to the game or program state they lead to.
RESUME_MENU_OPTIONS: dict[Enum, GameState | ProgramState] = {
    GameMenu.RESUME: GameState.PLAYING,
    GameMenu.BACK_TO_MENU: ProgramState.MAIN_MENU,
    GameMenu.QUIT_GAME: GameState.QUIT,
}

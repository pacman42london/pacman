from enum import Enum
from typing import Sequence
from shared_utils import (ProgramState,
                          DARK_THEME,
                          LIGHT_THEME,
                          GREYSCALE,
                          DisplayOptions)
from game.game_utils import GameState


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
    BACK_TO_MENU = "Return to main menu"
    QUIT_GAME = "Quit"


class MenuSignal(Enum):
    WINDOW_CLOSED = "window_closed"


class MenuLabels(Enum):
    ProgramMenu = "MAIN MENU"
    SettingsMenu = "SETTINGS"
    ThemeMenu = "COLOUR THEME"
    GameMenu = "PAUSE MENU"


class Menu:
    def __init__(self, fields: Sequence[Enum]) -> None:
        self.fields = fields
        self.title = ""
        self.selected = 0


MAIN_MENU_OPTIONS: dict[Enum, ProgramState] = {
    ProgramMenu.PLAY: ProgramState.GAME,
    ProgramMenu.HISCORES: ProgramState.HIGH_SCORES,
    ProgramMenu.SETTINGS: ProgramState.SETTINGS,
    ProgramMenu.QUIT: ProgramState.QUIT,
    MenuSignal.WINDOW_CLOSED: ProgramState.QUIT,
}


SETTINGS_OPTIONS: dict[Enum, ProgramState] = {
    SettingsMenu.CHEAT_MODE: ProgramState.CHEAT_MODE,
    SettingsMenu.COLOUR_THEME: ProgramState.COLOUR_THEME,
    SettingsMenu.RETURN: ProgramState.MAIN_MENU,
    MenuSignal.WINDOW_CLOSED: ProgramState.QUIT,
}


THEME_OPTIONS: dict[Enum, DisplayOptions | ProgramState] = {
    ThemeMenu.DARK_THEME: DARK_THEME,
    ThemeMenu.LIGHT_THEME: LIGHT_THEME,
    ThemeMenu.GREYSCALE: GREYSCALE,
    ThemeMenu.RETURN: ProgramState.SETTINGS,
    MenuSignal.WINDOW_CLOSED: ProgramState.QUIT,
}


RESUME_MENU_OPTIONS: dict[Enum, GameState | ProgramState] = {
    GameMenu.RESUME: GameState.PLAYING,
    GameMenu.BACK_TO_MENU: ProgramState.MAIN_MENU,
    GameMenu.QUIT_GAME: GameState.QUIT,
}

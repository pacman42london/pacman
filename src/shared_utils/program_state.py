from enum import Enum


class ProgramState(Enum):
    MAIN_MENU = "main menu"
    GAME = "game"
    HIGH_SCORES = "high scores"
    QUIT = "quit"

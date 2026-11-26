from .menu_engine import move_through_menu
from .menu_renderer import MenuRenderer
from .menu_state import Menu, MenuSignal
from typing import Generic, TypeVar, Any
import pygame
from enum import Enum

S = TypeVar("S")

class MenuLabels(Enum):
    ProgramMenu = "Main Menu"
    SettingsMenu = "Settings"
    ThemeMenu = "Colour Theme"
    GameMenu = ""

class MenuLoop(Generic[S]):
    def __init__(self, renderer: MenuRenderer,
                 actions: dict[Enum, S]) -> None:
        self.menu = Menu([k for k in actions if k != MenuSignal.WINDOW_CLOSED])
        self.raw_label = type(self.menu.fields[0]).__name__

        setattr(self.menu, "title", MenuLabels[self.raw_label].value)
        self.mr = renderer
        self.actions = actions

    def run(self) -> Any:
        while True:
            for event in pygame.event.get():
                choice = move_through_menu(self.menu, event)
                if choice is not None:
                    return self.actions[choice]
            self.mr.render(self.menu)

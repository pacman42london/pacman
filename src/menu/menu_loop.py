from .menu_engine import move_through_menu
from .menu_renderer import MenuRenderer
from .menu_state import Menu, MenuSignal, MenuLabels
from typing import Generic, TypeVar, Any
import pygame
from enum import Enum


S = TypeVar("S")


class MenuLoop(Generic[S]):
    def __init__(self, renderer: MenuRenderer,
                 actions: dict[Enum, S],
                 choice: int | None = None) -> None:
        self.menu = Menu([k for k in actions if k != MenuSignal.WINDOW_CLOSED])
        self.raw_label = type(self.menu.fields[0]).__name__

        setattr(self.menu, "title", MenuLabels[self.raw_label].value)
        self.mr = renderer
        self.actions = actions
        self.curr_choice = choice

    def run(self) -> Any:
        selected = 0 if self.curr_choice is None else self.curr_choice
        self.menu.selected = selected
        while True:
            for event in pygame.event.get():
                choice = move_through_menu(self.menu,
                                           event,
                                           curr_choice=selected)
                selected = choice[1]
                if choice[0] is not None:
                    return (self.actions[choice[0]], selected)
            self.mr.render(self.menu)

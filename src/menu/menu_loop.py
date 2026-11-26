from .menu_engine import move_through_menu
from .menu_renderer import MenuRenderer
from .menu_state import Menu, MenuSignal
from typing import Generic, TypeVar, Any
import pygame
from enum import Enum

S = TypeVar("S")


class MenuLoop(Generic[S]):
    def __init__(self, renderer: MenuRenderer,
                 actions: dict[Enum, S],
                 choice: int | None = None) -> None:
        self.menu = Menu([k for k in actions if k != MenuSignal.WINDOW_CLOSED])
        self.mr = renderer
        self.actions = actions
        self.curr_choice = choice

    def run(self) -> Any:
        selected = self.curr_choice
        while True:
            selected = (0 if selected is None else selected)
            #print(f"value to be passed to move_through: {selected}")
            #print(f"self.curr_chocie: {self.curr_choice}")
            for event in pygame.event.get():

                choice = move_through_menu(self.menu,
                                           event,
                                           curr_choice=selected)
                if choice[0] is not None:
                   # print("choice: ", choice[0], choice[1])
                    selected = choice[1]
                    return (self.actions[choice[0]], choice[1])
                else:
                    selected = choice[1]
            self.mr.render(self.menu)

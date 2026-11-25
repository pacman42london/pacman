from .menu_engine import move_through_menu
from .menu_renderer import MenuRenderer
from .menu_state import Menu, MenuSignal
from typing import Generic, TypeVar, Any
import pygame
from enum import Enum
"""
from preprocessors import Parser
import sys
from game import build_world
"""

S = TypeVar("S")


class MenuLoop(Generic[S]):
    def __init__(self, renderer: MenuRenderer,
                 actions: dict[Enum, S]) -> None:
        self.menu = Menu([k for k in actions if k != MenuSignal.WINDOW_CLOSED])
        self.mr = renderer
        self.actions = actions

    def run(self) -> Any:
        while True:
            for event in pygame.event.get():
                choice = move_through_menu(self.menu, event)
                if choice is not None:
                    print("Menu_loop self.actions[choice]: ", self.actions[choice])
                    return self.actions[choice]
            self.mr.render(self.menu)


"""
if __name__ == "__main__":
    pygame.init()
    size = (1200, 750)
    screen = pygame.display.set_mode(size)
    menu = {
            "resume":       GameState.PLAYING,
            "back_to_menu": GameState.MENU,
            "quit":         GameState.QUIT,
            }
    renderer = MenuRenderer(screen, size)
    result = MenuLoop[GameState](renderer, menu).run()
    print(result)
    pygame.quit()
"""

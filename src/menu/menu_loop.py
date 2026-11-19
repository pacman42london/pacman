from .menu_engine import move_through_menu, QUIT
from .menu_renderer import MenuRenderer
from .menu_state import Menu
from game import Session, GameState
from typing import Generic, TypeVar
import pygame
from preprocessors import Parser
import sys
from game import build_world

S = TypeVar("S")


class MenuLoop(Generic[S]):
    def __init__(self, renderer: MenuRenderer, actions) -> None:
        self.menu = Menu([k for k in actions if k != QUIT])
        self.mr = renderer
        self.actions = actions

    def run(self) -> S:
        while True:
            for event in pygame.event.get():
                choice = move_through_menu(self.menu, event)
                if choice is not None:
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

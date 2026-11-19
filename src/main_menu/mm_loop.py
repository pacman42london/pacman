from .mm_engine import move_through_menu
from .mm_renderer import MenuRenderer
from .mm_state import Menu
from game import Session, GameState
import pygame
"""
from preprocessors import Parser
import sys
from game import build_world
"""


class MenuLoop:
    def __init__(self, session: Session, renderer: MenuRenderer) -> None:
        self.session = session
        self.menu = Menu()
        self.mr = renderer

    def run(self) -> None:
        while self.session.state == GameState.MENU:
            self.mr.render(self.menu)
            for event in pygame.event.get():
                move_through_menu(self.session, self.menu, event)


"""
if __name__ == "__main__":
    pygame.init()
    size = (1200, 750)
    screen = pygame.display.set_mode(size)
    config = Parser().parse_config("../config.json")
    session = Session(build_world(config, 1), GameState.MENU)
    renderer = MenuRenderer(screen, size, Menu())
    sys.exit(MenuLoop(session, renderer).run())
"""

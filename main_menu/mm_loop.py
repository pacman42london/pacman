from .mm_engine import move_through_menu
from .mm_renderer import MenuRenderer
from .mm_state import Menu
from controller import Session, DisplayManager, GameState
import pygame


class MenuLoop:
    def __init__(self, dm: DisplayManager, session: Session) -> None:
        self.dm = dm
        self.session = session
        self.menu = Menu()
        self.dm.menu = MenuRenderer(self.dm.screen,
                                    (self.dm.s_width,
                                     self.dm.s_height),
                                    self.menu)

    def loop(self) -> None:
        while self.session.state == GameState.MENU:
            self.dm.render(self.session, "menu")
            for event in pygame.event.get():
                move_through_menu(self.session, self.menu, event)
            self.dm.clock.tick(60)


"""
if __name__ == "__main__":
    sys.exit(MenuLoop().loop())
"""

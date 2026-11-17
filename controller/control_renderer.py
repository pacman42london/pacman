from __future__ import annotations
from typing import TYPE_CHECKING, Any
from .state import Session, GameState
import pygame
import sys

if TYPE_CHECKING:
    from main_menu import MenuRenderer
    from game import GameRenderer
    from highscores import HighscoresRenderer


class DisplayManager:
    """
    Responsible for overall display management and selecting relevant renderer
    """

    def __init__(self, screen_size: Any, menu: MenuRenderer,
                 game: GameRenderer,
                 highscores: HighscoresRenderer) -> None:
        self.screen_width, self.screen_height = screen_size
        pygame.init()
        self.screen = pygame.display.set_mode(
            (self.screen_width, self.screen_height))
        self.clock = pygame.time.Clock()
        """
        self.menu = MenuRenderer()
        self.game = GameRenderer(self.screen,
                                 (self.screen_width, self.screen_height))
        self.hiscores = HiscoresRenderer()
        """
        self.menu = menu
        self.game = game
        self.highscores = highscores

    def render(self, session: Session,
               menu: str, hiscores: str) -> None:
        #  Change grid to world
        """
        Selects relevant renderer
        """
        if session.state == GameState.PLAYING:
            self.game.setup_maze(session.world)
            self.game.render_game(session)
        if session.state == GameState.MENU:
            pygame.quit()
            sys.exit()

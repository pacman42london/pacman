from __future__ import annotations
from typing import TYPE_CHECKING, Any, Optional
from .state import Session, GameState
import pygame

if TYPE_CHECKING:
    from main_menu import MenuRenderer
    from game import GameRenderer
    from highscores import HighscoresRenderer


class DisplayManager:
    """
    Responsible for overall display management and selecting relevant renderer
    """
    """
    def __init__(self, screen_size: Any, screen: Any,
                 menu: Optional(MenuRenderer),
                 game: Optional(GameRenderer),
                 highscores: Optional(HighscoresRenderer)) -> None:
    """
    def __init__(self, screen_size: Any, screen: Any,
                 menu: Optional[MenuRenderer] = None,
                 game: Optional[GameRenderer] = None,
                 highscores: Optional[HighscoresRenderer] = None) -> None:
        self.s_width, self.s_height = screen_size
        pygame.init()
        self.screen = screen
        self.clock = pygame.time.Clock()
        self.menu = menu
        self.game = game
        self.highscores = highscores

    # def render(self, session: Session,
    #           menu: str, highscores: str) -> None:
    def render(self, session: Session, mode: str) -> None:
        #  Change grid to world
        """
        Selects relevant renderer
        """

        if session.state == GameState.PLAYING and self.game:
            self.game.setup_maze(session.world)
            self.game.render_game(session)
        if session.state == GameState.MENU and self.menu:
            self.menu.render_menu()

from .game_engine import handle_keystroke, update
from .game_renderer import GameRenderer
from .game_utils import Session, GameState
import pygame


class GameLoop:
    def __init__(self, session: Session, renderer: GameRenderer):
        self.session = session
        self.gr = renderer

    def run(self) -> GameState:
        session = self.session
        clock = pygame.time.Clock()
        while session.state == GameState.PLAYING:
            dt = clock.tick(60) / 1000
            handle_keystroke(session, pygame.event.get())
            update(session, dt)
            self.gr.render_game(session)
        return session.state

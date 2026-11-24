from preprocessors import Parser
from .game_renderer import GameRenderer
from .game_utils import GameState, Session
from .game_engine import build_world, handle_keystroke, update
from menu import MenuRenderer, MenuLoop, GameMenu
from shared_utils import ProgramState, DisplayOptions
from enum import Enum
import pygame


class GameController:
    """
    Responsible for running the game when in PromgramState.GAME
    Includes countdown, multiple levels, pause menu feature
    Game over/ win/ quit at end leads to ProgramState.HighScores
    or ProgramState.MainMenu
    """
    def __init__(self, config_file: str,
                 screen: pygame.Surface,
                 display_options: DisplayOptions) -> None:
        self.config = Parser().parse_config(config_file)
        self.num_lvl = len(self.config.levels)
        self.session = Session(build_world(self.config, 1),
                               GameState.PLAYING)

        self.gr = GameRenderer(screen, display_options)
        self.mr = MenuRenderer(screen, display_options)
        self.level = 1
        self.gr.setup_maze(self.session.world)
        self.m_options: dict[Enum, GameState | ProgramState] = {
                GameMenu.RESUME: GameState.PLAYING,
                GameMenu.BACK_TO_MENU: ProgramState.MAIN_MENU,
                GameMenu.QUIT_GAME: GameState.QUIT,
            }

    def load_level(self, level: int) -> None:
        self.level = level
        self.session.world = build_world(self.config, level)
        self.session.state = GameState.PLAYING
        self.gr.setup_maze(self.session.world)
        self.gr.countdown_game(self.session)

    def run(self) -> GameState:
        session = self.session
        clock = pygame.time.Clock()
        while session.state == GameState.PLAYING:
            dt = clock.tick(60) / 1000
            handle_keystroke(session, pygame.event.get())
            update(session, dt)
            self.gr.render_game(session)
        return session.state

    def game_loop(self) -> ProgramState:
        self.gr.countdown_game(self.session)
        while True:
            state = self.run()
            if state == GameState.QUIT:
                return ProgramState.HIGH_SCORES
            if state == GameState.MENU:
                self.session.state = MenuLoop[GameState](self.mr,
                                                         self.m_options).run()
                if self.session.state == GameState.BACK_TO_MAIN_MENU:
                    return ProgramState.MAIN_MENU
                if self.session.state == GameState.QUIT:
                    return ProgramState.QUIT
                self.session.state == GameState.PLAYING
                continue
            if state == GameState.LEVEL_COMPLETE:
                self.gr.level_complete()
                if self.level == self.num_lvl:
                    # or highscores? animation?
                    return ProgramState.QUIT
                self.load_level(self.level+1)
                continue
            return ProgramState.MAIN_MENU

from preprocessors import Parser
from .game_loop import GameLoop
from .game_renderer import GameRenderer
from .state import GameState, Session
from .game_engine import build_world
from menu import MenuRenderer, MenuLoop, GameMenu
from shared_utils import ProgramState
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
                 screen_dimensions: tuple[int, int]) -> None:
        self.config = Parser().parse_config(config_file)
        self.num_lvl = len(self.config.levels)
        self.session = Session(build_world(self.config, 1),
                               GameState.PLAYING)

        self.gr = GameRenderer(screen, screen_dimensions)
        self.mr = MenuRenderer(screen, screen_dimensions)
        self.loop = GameLoop(self.session, self.gr)
        self.level = 1
        self.gr.setup_maze(self.session.world)
        self.m_options: dict[Enum, GameState | ProgramState] = {
                GameMenu.RESUME: GameState.PLAYING,
                # GameMenu.SETTINGS: GameState.SETTINGS,
                GameMenu.BACK_TO_MENU: ProgramState.MAIN_MENU,
                GameMenu.QUIT_GAME: GameState.QUIT,
            }
        # self.gr.level_complete()
        # self.gr.countdown_game(session)

    def load_level(self, level: int) -> None:
        self.level = level
        self.session.world = build_world(self.config, level)
        self.session.state = GameState.PLAYING
        self.gr.setup_maze(self.session.world)
        self.gr.countdown_game(self.session)

    def game_loop(self) -> ProgramState:
        self.gr.countdown_game(self.session)
        while True:
            state = self.loop.run()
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


"""
if __name__ == "__main__":
    pygame.init()
    size = (1200, 750)
    screen = pygame.display.set_mode(size)
    gc = GameController("../config.json", screen, size)
    print(gc.game_loop())
    pygame.quit()
"""

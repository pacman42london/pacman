from preprocessors import Parser
from .game_loop import GameLoop
from .game_renderer import GameRenderer
from .state import GameState, Session
from .game_engine import build_world
from main_menu import MenuRenderer, MenuLoop, QUIT, GameMenu, ProgramMenu
from shared_utils import ProgramState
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
                               GameState.MENU)

        self.gr = GameRenderer(screen, screen_dimensions)
        self.mr = MenuRenderer(screen, size)
        self.loop = GameLoop(self.session, self.gr)
        self.level = 1
        self.gr.setup_maze(self.session.world)
        """
        self.m_options = {
            "resume": GameState.PLAYING,
            "back_to_menu": GameState.MENU,
            "quit": GameState.QUIT,
            }
        """
        self.m_options = {
                GameMenu.PLAY: GameState.PLAYING,
                # GameMenu.SETTINGS: GameState.SETTINGS,
                GameMenu.QUIT: GameState.QUIT,
                QUIT: GameState.QUIT,
            }
        """
        gr.setup_maze(self.session.world)
        gr.render_game(self.session)
        self.gr = gr
        """

    def load_level(self, level: int) -> None:
        self.level = level
        self.session.world = build_world(self.config, level)
        self.session.state = GameState.PLAYING
        self.gr.setup_maze(self.session.world)

    def game_loop(self) -> ProgramState:
        while True:
            state = self.loop.run()
            if state == GameState.QUIT:
                return ProgramState.QUIT
            if state == GameState.MENU:
                # """
                self.session.state = MenuLoop[GameState](self.mr, self.m_options).run()
                print("hgame_controller ----> ", self.session.state)
                if self.session.state == GameState.QUIT:
                    return ProgramState.QUIT
                # """
                self.session.state == GameState.PLAYING
                continue
            if state == GameState.LEVEL_COMPLETE:
                if self.level == self.num_lvl:
                    # or highscores? animation?
                    return ProgramState.QUIT
                self.load_level(self.level+1)
                continue
            return ProgramState.QUIT


if __name__ == "__main__":
    pygame.init()
    size = (1200, 750)
    screen = pygame.display.set_mode(size)
    gc = GameController("../config.json", screen, size)
    print(gc.game_loop())
    pygame.quit()

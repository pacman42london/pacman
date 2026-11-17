# from preprocessors import MazeGenerator, MazeAdapter
from preprocessors import Parser
from .state import GameState, Session
from .control_renderer import DisplayManager
from game import build_world, GameLoop
import pygame
import sys
from main_menu import MenuRenderer
from game import GameRenderer
from highscores import HighscoresRenderer


class MainLoop:
    def __init__(self) -> None:
        self.screen_w = 1280
        self.screen_h = 720
        self.screen = pygame.display.set_mode((self.screen_w,
                                               self.screen_h))
        self.dm = DisplayManager((1280, 720),
                                 MenuRenderer(),
                                 GameRenderer(self.screen,
                                              (self.screen_w,
                                               self.screen_h)),
                                 HighscoresRenderer())
        self.config = Parser().parse_config("config.json")
        self.num_lvl = len(self.config.levels)
        self.sessions = [Session(build_world(self.config, i+1),
                                 level=i+1)
                         for i in range(self.num_lvl)]

    def loop(self) -> int:
        for idx, session in enumerate(self.sessions):
            if session.state == GameState.MENU:
                self.sessions[idx].state = GameState.PLAYING
                GameLoop(self.dm, session).loop()
        return 0


if __name__ == "__main__":
    sys.exit(MainLoop().loop())

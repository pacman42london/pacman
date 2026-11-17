from preprocessors import Parser
from .state import GameState, Session
from .control_renderer import DisplayManager
from game import build_world, GameLoop
import pygame
import sys
from main_menu import MenuLoop


class MainLoop:
    def __init__(self) -> None:
        self.screen_w = 1280
        self.screen_h = 720
        self.screen = pygame.display.set_mode((self.screen_w,
                                               self.screen_h))
        self.dm = DisplayManager((1280, 720), self.screen)
        """
                                 MenuRenderer(),
                                 GameRenderer(self.screen,
                                              (self.screen_w,
                                               self.screen_h)),
                                 HighscoresRenderer())
        """
        self.config = Parser().parse_config("config.json")
        self.num_lvl = len(self.config.levels)
        self.sessions = [Session(build_world(self.config, i+1),
                                 level=i+1)
                         for i in range(self.num_lvl)]

    def loop(self) -> int:
        for idx, session in enumerate(self.sessions):
            if idx > 0:
                session.state = GameState.PLAYING
            while session.world.time_left >= 0:
                if session.state == GameState.MENU:
                    MenuLoop(self.dm, session).loop()
                if session.state == GameState.QUIT:
                    pygame.quit()
                    return 0
                GameLoop(self.dm, session).loop()
        pygame.quit()
        return 0


if __name__ == "__main__":
    sys.exit(MainLoop().loop())

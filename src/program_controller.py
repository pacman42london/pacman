from game import GameController
from menu import MenuRenderer, MenuLoop, ProgramMenu, SettingsMenu
from shared_utils import ProgramState
from high_scores import HiscoresController
from enum import Enum
import pygame


class ProgramController:
    """
    This will be where the main controller loop is.
    Depending on the state, launch corresponding controller
    """
    def __init__(self) -> None:
        self.screen_width = 1280
        self.screen_height = 720
        pygame.init()
        self.screen = pygame.display.set_mode(
            (self.screen_width, self.screen_height))
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 40)
        self.program_state = ProgramState.MAIN_MENU
        self.mr = MenuRenderer(self.screen,
                               (self.screen_width,
                                self.screen_height))
        self.m_options: dict[Enum, ProgramState] = {
            ProgramMenu.PLAY: ProgramState.GAME,
            ProgramMenu.QUIT: ProgramState.QUIT,
            ProgramMenu.SETTINGS: ProgramState.SETTINGS,
            }
        self.set_options: dict[Enum, ProgramState] = {
            SettingsMenu.CHEAT_MODE: ProgramState.CHEAT_MODE,
            SettingsMenu.RETURN: ProgramState.MAIN_MENU,
            }

    def program_loop(self) -> None:
        state = self.program_state
        while self.program_state != ProgramState.QUIT:

            if state == ProgramState.MAIN_MENU:
                state = MenuLoop[ProgramState](self.mr,
                                               self.m_options).run()
                if state == ProgramState.SETTINGS:
                    state = MenuLoop[ProgramState](self.mr,
                                                   self.set_options).run()
                continue
            elif (state == ProgramState.GAME
                  or state == ProgramState.CHEAT_MODE):
                self.gc = GameController("config.json",
                                         self.screen,
                                         (self.screen_width,
                                          self.screen_height),
                                         mode=state)
                state = self.gc.game_loop()
                score = self.gc.session.score
                print(score)

            elif state == ProgramState.HIGH_SCORES:
                # run high scores controller
                self.hsc = HiscoresController("hiscores.json",
                                              self.screen,
                                              (self.screen_width,
                                               self.screen_height))
                state = self.hsc.hiscores_loop(score)

            self.program_state = state
        pygame.quit()

from game import GameController
from menu import (MenuRenderer,
                  MenuLoop,
                  ProgramMenu,
                  SettingsMenu,
                  ThemeMenu,
                  MenuSignal)
from shared_utils import ProgramState
from high_scores import HiscoresController, HiscoresState
from enum import Enum
import pygame
from shared_utils import DARK_THEME, LIGHT_THEME, GREYSCALE, DisplayOptions


class ProgramController:
    """
    This will be where the main controller loop is.
    Depending on the state, launch corresponding controller
    """
    def __init__(self) -> None:
        self.display_options = LIGHT_THEME
        pygame.init()
        self.screen = pygame.display.set_mode(
            (self.display_options.screen_width,
             self.display_options.screen_height))
        self.clock = pygame.time.Clock()
        self.program_state = ProgramState.MAIN_MENU
        self.mr = MenuRenderer(self.screen,
                               self.display_options)
        self.score = 0
        self.m_options: dict[Enum, ProgramState] = {
            ProgramMenu.PLAY: ProgramState.GAME,
            ProgramMenu.HISCORES: ProgramState.HIGH_SCORES,
            ProgramMenu.SETTINGS: ProgramState.SETTINGS,
            ProgramMenu.QUIT: ProgramState.QUIT,
            MenuSignal.WINDOW_CLOSED: ProgramState.QUIT,
            }
        self.set_options: dict[Enum, ProgramState] = {
            SettingsMenu.CHEAT_MODE: ProgramState.CHEAT_MODE,
            SettingsMenu.COLOUR_THEME: ProgramState.COLOUR_THEME,
            SettingsMenu.RETURN: ProgramState.MAIN_MENU,
            MenuSignal.WINDOW_CLOSED: ProgramState.QUIT,
            }
        self.t_opts: dict[Enum, DisplayOptions | ProgramState] = {
            ThemeMenu.DARK_THEME: DARK_THEME,
            ThemeMenu.LIGHT_THEME: LIGHT_THEME,
            ThemeMenu.GREYSCALE: GREYSCALE,
            ThemeMenu.RETURN: ProgramState.SETTINGS,
            MenuSignal.WINDOW_CLOSED: ProgramState.QUIT,

                }

    def program_loop(self) -> None:
        state = self.program_state
        while self.program_state != ProgramState.QUIT:
            if state == ProgramState.MAIN_MENU:
                state, choice = MenuLoop[ProgramState](self.mr,
                                                       self.m_options,
                                                       choice=0).run()
                if state == ProgramState.HIGH_SCORES:
                    self.hsc = HiscoresController("hiscores.json",
                                                  self.screen,
                                                  self.display_options)
                    state = self.hsc.hiscores_loop(self.score)
            elif state == ProgramState.SETTINGS:
                state, choice = MenuLoop[ProgramState](self.mr,
                                                       self.set_options,
                                                       choice=0).run()
            elif state == ProgramState.COLOUR_THEME:
                choice = 0
                while True:
                    result, choice = MenuLoop[DisplayOptions
                                              | ProgramState](self.mr,
                                                              self.t_opts,
                                                              choice).run()
                    if isinstance(result, ProgramState):
                        state = result
                        break
                    self.display_options = result
                    self.mr = MenuRenderer(self.screen,
                                           self.display_options)
            elif (state == ProgramState.GAME
                  or state == ProgramState.CHEAT_MODE):
                self.gc = GameController("config.json",
                                         self.screen,
                                         self.display_options,
                                         state)
                state = self.gc.game_loop()
                self.score = self.gc.session.score
            elif state == ProgramState.HIGH_SCORES:
                self.hsc = HiscoresController("hiscores.json",
                                              self.screen,
                                              self.display_options,
                                              state=HiscoresState.ENTER_SCORE)
                state = self.hsc.hiscores_loop(self.score)
            self.program_state = state
        pygame.quit()

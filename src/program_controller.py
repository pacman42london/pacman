from game import GameController
from menu import (MenuRenderer,
                  MenuLoop,
                  ProgramMenu,
                  SettingsMenu,
                  ThemeMenu)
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
            }
        self.set_options: dict[Enum, ProgramState] = {
            SettingsMenu.CHEAT_MODE: ProgramState.CHEAT_MODE,
            SettingsMenu.COLOUR_THEME: ProgramState.COLOUR_THEME,
            SettingsMenu.RETURN: ProgramState.MAIN_MENU,
            }
        self.t_opts: dict[Enum, DisplayOptions | ProgramState] = {
            ThemeMenu.DARK_THEME: DARK_THEME,
            ThemeMenu.LIGHT_THEME: LIGHT_THEME,
            ThemeMenu.GREYSCALE: GREYSCALE,
            ThemeMenu.RETURN: ProgramState.MAIN_MENU,

                }

    def program_loop(self) -> None:
        state = self.program_state
        choice = 0
        while self.program_state != ProgramState.QUIT:

            if state == ProgramState.MAIN_MENU:
                state, choice = MenuLoop[ProgramState](self.mr,
                                                       self.m_options,
                                                       choice).run()
                print(f"program_controller - CHOICE: {choice}, STATE: {state}")
                if state == ProgramState.HIGH_SCORES:
                    self.hsc = HiscoresController("hiscores.json",
                                                  self.screen,
                                                  self.display_options)
                    state = self.hsc.hiscores_loop(self.score)
                if state == ProgramState.SETTINGS:
                    state, choice = MenuLoop[ProgramState](self.mr,
                                                   self.set_options,
                                                           choice).run()
                    if state == ProgramState.COLOUR_THEME:
                        print("CHOICE ", choice)
                        state, choice = MenuLoop[DisplayOptions
                                         | ProgramState](self.mr,
                                                         self.t_opts,
                                                         choice).run()
                        while state != ProgramState.MAIN_MENU:
                            self.display_options = state
                            self.mr = MenuRenderer(self.screen,
                                                   self.display_options)
                            state, choice = MenuLoop[DisplayOptions
                                             | ProgramState](self.mr,
                                                             self.t_opts,
                                                             choice).run()
                continue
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

from game import GameController
from menu import (MenuRenderer,
                  MenuLoop,
                  ProgramMenu,
                  SettingsMenu,
                  ThemeMenu)
from shared_utils import ProgramState, ThemeState
from high_scores import HiscoresController
from enum import Enum
import pygame
from shared_utils import DisplayOptions, DARK_THEME, LIGHT_THEME, GREYSCALE


class ProgramController:
    """
    This will be where the main controller loop is.
    Depending on the state, launch corresponding controller
    """
    def __init__(self) -> None:
        self.display_options = DARK_THEME
        pygame.init()
        self.screen = pygame.display.set_mode(
            (self.display_options.screen_width,
             self.display_options.screen_height))
        self.clock = pygame.time.Clock()
        self.program_state = ProgramState.MAIN_MENU
        self.mr = MenuRenderer(self.screen,
                               self.display_options)
        self.m_options: dict[Enum, ProgramState] = {
            ProgramMenu.PLAY: ProgramState.GAME,
            ProgramMenu.QUIT: ProgramState.QUIT,
            ProgramMenu.SETTINGS: ProgramState.SETTINGS,
            }
        self.set_options: dict[Enum, ProgramState] = {
            SettingsMenu.CHEAT_MODE: ProgramState.CHEAT_MODE,
            SettingsMenu.COLOUR_THEME: ProgramState.COLOUR_THEME,
            SettingsMenu.RETURN: ProgramState.MAIN_MENU,
            }
        self.theme_options: dict[Enum, ThemeState | ProgramState] = {
            ThemeMenu.DARK_THEME: ThemeState.DARK_THEME,
            ThemeMenu.LIGHT_THEME: ThemeState.LIGHT_THEME,
            ThemeMenu.GREYSCALE: ThemeState.GREYSCALE,
            ThemeMenu.RETURN: ProgramState.MAIN_MENU,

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
                    if state == ProgramState.COLOUR_THEME:
                        state = MenuLoop[ProgramState](self.mr,
                                                       self.theme_options).run()
                        print("state", state.name)
                        if state == ThemeState.DARK_THEME:
                            self.display_options = DARK_THEME
                        if state == ThemeState.LIGHT_THEME:
                            self.display_options = LIGHT_THEME
                        if state == ThemeState.GREYSCALE:
                            self.display_options = GREYSCALE
                        self.mr = MenuRenderer(self.screen,
                                               self.display_options)
                        state = MenuLoop[ProgramState](self.mr,
                                                       self.theme_options).run()
                        #state = ProgramState.SETTINGS
                        print("after colour setting:", state)
                continue
            elif (state == ProgramState.GAME
                  or state == ProgramState.CHEAT_MODE):
                self.gc = GameController("config.json",
                                         self.screen,
                                         self.display_options,
                                         state)
                state = self.gc.game_loop()
                score = self.gc.session.score

            elif state == ProgramState.HIGH_SCORES:
                # run high scores controller
                self.hsc = HiscoresController("hiscores.json",
                                              self.screen,
                                              self.display_options)
                state = self.hsc.hiscores_loop(score)

            self.program_state = state
        pygame.quit()

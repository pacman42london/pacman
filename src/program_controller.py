from game import GameController
from menu import MenuRenderer, MenuLoop, ProgramMenu
from shared_utils import ProgramState
from high_scores import HiscoresController
from enum import Enum
import pygame
from shared_utils import DisplayOptions, DARK_THEME


class ProgramController:
    """
    This will be where the main controller loop is.
    Depending on the state, launch corresponding controller
    """
    def __init__(self, display_options: DisplayOptions = DARK_THEME
                 ) -> None:
        self.display_options = display_options
        pygame.init()
        self.screen = pygame.display.set_mode(
            (self.display_options.screen_width,
             self.display_options.screen_height))
        self.clock = pygame.time.Clock()
        self.program_state = ProgramState.MAIN_MENU
        self.mr = MenuRenderer(self.screen,
                               display_options)
        self.m_options: dict[Enum, ProgramState] = {
            ProgramMenu.PLAY: ProgramState.GAME,
            # GameMenu.SETTINGS: GameState.SETTINGS,
            ProgramMenu.QUIT: ProgramState.QUIT,
            }

    def program_loop(self) -> None:
        state = self.program_state
        while self.program_state != ProgramState.QUIT:

            if state == ProgramState.MAIN_MENU:
                state = MenuLoop[ProgramState](self.mr,
                                               self.m_options).run()
                continue
            elif state == ProgramState.GAME:
                self.gc = GameController("config.json",
                                         self.screen,
                                         self.display_options)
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

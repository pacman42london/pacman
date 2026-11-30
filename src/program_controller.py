from game import GameController
from menu import (MenuRenderer,
                  MenuLoop,
                  MAIN_MENU_OPTIONS,
                  SETTINGS_OPTIONS,
                  THEME_OPTIONS)
from shared_utils import ProgramState, DARK_THEME, DisplayOptions, TitleScreen
from high_scores import HiscoresController, HiscoresState
import pygame


class ProgramController:
    """
    Provide methods for running the program loop at highest level.

    Directs the program to different controllers depending on ProgramState.

    Attributes:
        config_file: Configuration file for the game levels.
        screen: The main Pygame surface used to display the program.
        display_options: Configuration options for the display.
        clock: The Pygame clock to keep track of game ticks.
        program_state: Current ProgramState, intialised as TITLE_SCREEN.

        ts: TitleScreen controller.
        mr: MenuRenderer for the program that gets reused for menus.

        score: Player's current score, initialised = 0.
        m_options: Main menu options.
        set_options: Setting menu options.
        t_options: Theme menu options.
    """

    def __init__(self, config_file: str) -> None:
        """
        Initialise ProgramController instance.

        Args:
            config_file: complete path of the config file to be used.

        Returns:
            None
        """

        self.display_options = DARK_THEME
        pygame.init()
        self.config_file = config_file
        self.screen = pygame.display.set_mode(
            (self.display_options.screen_width,
             self.display_options.screen_height))
        self.clock = pygame.time.Clock()
        self.program_state = ProgramState.TITLE_SCREEN
        self.ts = TitleScreen(self.screen, self.display_options)
        self.mr = MenuRenderer(self.screen,
                               self.display_options)
        self.score = 0
        self.m_options = MAIN_MENU_OPTIONS
        self.set_options = SETTINGS_OPTIONS
        self.t_opts = THEME_OPTIONS

    def program_loop(self) -> None:
        """
        Run the main program loop i.e. the entire program/game.

        Args:
            None

        Returns:
            None
        """

        state = self.program_state
        while self.program_state != ProgramState.QUIT:
            if state == ProgramState.TITLE_SCREEN:
                state = self.ts.run_title_screen()
            elif state == ProgramState.MAIN_MENU:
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
                self.gc = GameController(self.config_file,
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

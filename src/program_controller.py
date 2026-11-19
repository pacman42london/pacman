from game import GameController
from main_menu import MenuRenderer, MenuLoop, ProgramMenu
from shared_utils import ProgramState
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
        self.mr = MenuRenderer(self.screen, (self.screen_width, self.screen.height))
        self.m_options = {
            ProgramMenu.PLAY: ProgramState.GAME,
            # GameMenu.SETTINGS: GameState.SETTINGS,
            ProgramMenu.QUIT: ProgramState.QUIT,
            }


        self.gc = GameController("config.json",
                                 self.screen,
                                 (self.screen_width, self.screen_height))

    # def create_controllers(self):
    def program_loop(self) -> None:
        state = self.program_state
        while self.program_state != ProgramState.QUIT:

            if state == ProgramState.MAIN_MENU:
                state = MenuLoop[ProgramState](self.mr,
                                       self.m_options).run()
                # if state == GameState.Menu:
                #    state = ProgramState.GAME
                print("MENU Program controller state --> ", state)
                continue
            elif state == ProgramState.GAME:
                print(" --- Program controller(b): ", state)
                state = self.gc.game_loop()
                print(" --- Program controller(a): ", state)

            elif state == ProgramState.HIGH_SCORES:
                # run high scores controller
                pass
            self.program_state = state
        pygame.quit()

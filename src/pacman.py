from game import GameController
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
        self.program_state = ProgramState.GAME
        self.gc = GameController("config.json",
                                 self.screen,
                                 (self.screen_width, self.screen_height))

    # def create_controllers(self):
    def program_loop(self) -> None:
        state = self.program_state
        while state != ProgramState.QUIT:
            if state == ProgramState.MAIN_MENU:
                # run main menu controller
                break
            elif self.program_state == ProgramState.GAME:
                state = self.gc.game_loop()
            elif state == ProgramState.HIGH_SCORES:
                # run high scores controller
                pass


def main() -> None:
    pc = ProgramController()
    pc.program_loop()
    pygame.quit()


if __name__ == "__main__":
    main()

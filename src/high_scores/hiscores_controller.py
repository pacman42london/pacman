from .hiscores_states import HiscoresState
from shared_utils import ProgramState
from .hiscores_engine import HiscoresEngine
from .hiscores_renderer import HiscoresRenderer
import pygame


class HiscoresController:
    """
    Controls high scores entry and viewing.
    Uses HiscoresEngine and HiscoresRenderer
    """
    def __init__(self, hiscores_file: str,
                 screen: pygame.Surface,
                 screen_dimensions: tuple[int, int]) -> None:
        self.hse = HiscoresEngine(hiscores_file)
        self.hsr = HiscoresRenderer(screen, screen_dimensions)
        self.state = HiscoresState.ENTER_SCORE

    def hiscores_loop(self) -> ProgramState:
        while self.state != HiscoresState.RETURN_TO_MM:

            if self.state == HiscoresState.ENTER_SCORE:
                self.state = self.hse.handle_keystroke_enter(
                    pygame.event.get())
                # render

            elif self.state == HiscoresState.VIEW_HISCORES:
                self.state = self.hse.handle_keystroke_view(
                    pygame.event.get())
                # render

            elif self.state == HiscoresState.CONFIRM_RETURN:
                pass

        return ProgramState.MAIN_MENU

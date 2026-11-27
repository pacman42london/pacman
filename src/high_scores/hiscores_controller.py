from .hiscores_states import HiscoresState
from shared_utils import ProgramState
from .hiscores_engine import HiscoresEngine
from .hiscores_renderer import HiscoresRenderer
import pygame
from shared_utils import DisplayOptions, ReturnScreen


class HiscoresController:
    """
    Controls high scores entry and viewing.
    Uses HiscoresEngine and HiscoresRenderer
    """
    def __init__(self, hiscores_file: str,
                 screen: pygame.Surface,
                 display_options: DisplayOptions,
                 state: HiscoresState = HiscoresState.VIEW_HISCORES) -> None:
        self.hse = HiscoresEngine(hiscores_file)
        self.hsr = HiscoresRenderer(screen, display_options)
        self.state = state
        self.prev_state: HiscoresState = state
        self.return_screen = ReturnScreen(screen, display_options)

    def hiscores_loop(self, score: int) -> ProgramState:
        while self.state != HiscoresState.RETURN_TO_MM:

            if self.state == HiscoresState.ENTER_SCORE:
                self.hse.enter_new_score(score)
                self.hsr.render_entry_page(self.hse.current_name, score)
                self.prev_state = self.state
                self.state = self.hse.handle_keystroke_enter(
                    pygame.event.get())

            elif self.state == HiscoresState.VIEW_HISCORES:
                self.hse.sort_scores()
                self.hsr.render_leaderboard(self.hse.hiscores,
                                            self.hse.curent_page)
                self.prev_state = self.state
                self.state = self.hse.handle_keystroke_view(
                    pygame.event.get())

            elif self.state == HiscoresState.CONFIRM_RETURN:
                self.return_screen.render_confirm_return(
                    "return to the main menu?",)
                self.state = self.return_screen.handle_keystroke_return(
                    pygame.event.get(),
                    self.state,
                    HiscoresState.RETURN_TO_MM,
                    self.prev_state)
                # self.hsr.render_confirm_return(self.hse.return_state)
                # self.state = self.hse.handle_keystroke_return_to_mm(
                #     pygame.event.get())

        return ProgramState.MAIN_MENU

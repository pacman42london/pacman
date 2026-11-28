from .hiscores_states import HiscoresState
from shared_utils import ProgramState
from .hiscores_engine import HiscoresEngine
from .hiscores_renderer import HiscoresRenderer
import pygame
from shared_utils import DisplayOptions, ReturnScreen


class HiscoresController:
    """
    Control high scores loops for entry, viewing and returning to main menu.

    Attributes:
        hse: Initialised HiscoresEngine instance.
        hsr: Initialised HiscoresRenderer instance.
        state: Current HiscoresState.
        prev_state: Previous HiscoresState, initially = state.
        return_screen: Initialised ReturnScreen instance.
    """
    def __init__(self, hiscores_file: str,
                 screen: pygame.Surface,
                 display_options: DisplayOptions,
                 state: HiscoresState = HiscoresState.VIEW_HISCORES) -> None:
        """
        Initialise HiscoresController instance with configuration.

        Args:
            hiscores_file: Filepath to the high scores json file location.
            screen: The main Pygame surface used to display the program.
            display_options: Configuration options for the display.
            state: Current HiscoresState, default set to view high scores.

        Returns:
            None
        """

        self.hse = HiscoresEngine(hiscores_file)
        self.hsr = HiscoresRenderer(screen, display_options)
        self.state = state
        self.prev_state: HiscoresState = state
        self.return_screen = ReturnScreen(screen, display_options)

    def hiscores_loop(self, score: int) -> ProgramState:
        """
        Select and run engine and renderer methods corresponding to state.

        Args:
            score: Score of the player's current game.

        Returns:
            The ProgramState indicating to which screen to transition.
        """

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
                return_state = self.return_screen.confirm_return(
                    "return to the main menu?")
                if return_state is True:
                    self.state = HiscoresState.RETURN_TO_MM
                elif return_state is False:
                    self.state = self.prev_state

        return ProgramState.MAIN_MENU

from .hiscores_states import HiscoresState
from shared_utils import ProgramState
from .hiscores_engine import HiscoresEngine
from .hiscores_renderer import HiscoresRenderer


class HiscoresController:
    """
    Controls high scores entry and viewing.
    Uses HiscoresEngine and HiscoresRenderer
    """
    def __init__(self) -> None:
        self.hse = HiscoresEngine()
        self.hsr = HiscoresRenderer()
        self.state = HiscoresState.ENTER_SCORE

    def hiscores_loop(self) -> ProgramState:
        while self.state != HiscoresState.RETURN_TO_MM:

            if self.state == HiscoresState.ENTER_SCORE:
                pass

            elif self.state == HiscoresState.VIEW_HISCORES:
                pass

            elif self.state == HiscoresState.CONFIRM_RETURN:
                pass

        return ProgramState.MAIN_MENU

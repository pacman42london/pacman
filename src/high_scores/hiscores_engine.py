from .hiscores_states import HiscoresState


class HiscoresEngine:
    """
    Backend of hiscores.
    Methods to enter new scores, view scores, handle kb inputs,
    output and parse hiscores json file.
    """
    def __init__(self, hiscores_file: str) -> None:
        self.state = HiscoresState.ENTER_SCORE
        self.file = hiscores_file

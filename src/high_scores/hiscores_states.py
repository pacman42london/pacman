from enum import Enum


class HiscoresState(Enum):
    """
    Defines the possible states of the hiscores controller.
    """

    ENTER_SCORE = "enter_score"
    VIEW_HISCORES = "view_hiscores"
    CONFIRM_RETURN = "confirm_return_to_main_menu"
    RETURN_TO_MM = "return_to_main_menu"

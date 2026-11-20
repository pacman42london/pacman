from enum import Enum


class HiscoresStates(Enum):
    ENTER_SCORE = "enter_score"
    VIEW_HISCORES = "view_hiscores"
    RETURN_TO_MM = "return_to_main_menu"
    CONFIRM_RETURN = "confirm_return_to_main_menu"

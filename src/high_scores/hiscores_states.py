from enum import Enum


class HiscoresState(Enum):
    ENTER_SCORE = "enter_score"
    VIEW_HISCORES = "view_hiscores"
    CONFIRM_RETURN = "confirm_return_to_main_menu"
    RETURN_TO_MM = "return_to_main_menu"


class HiscoresReturnState(Enum):
    YES = "yes"
    NO = "no"

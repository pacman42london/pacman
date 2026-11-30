import pytest
from shared_utils import ReturnScreen, ReturnState, DisplayOptions
import pygame
import os
os.environ["SDL_VIDEODRIVER"] = "dummy"


"""
Run with
uv run pytest testing/hiscores/test_return_screen_keystroke.py -v -s
to show individual tests (-v) and output (-s)
"""


@pytest.fixture
def return_screen() -> ReturnScreen:
    display_options = DisplayOptions()
    screen = pygame.display.set_mode(
        (display_options.screen_width,
         display_options.screen_height))
    rs = ReturnScreen(screen, display_options)
    return rs


@pytest.mark.parametrize(
    "keystroke, initial_r_state, expected_r_state, return_value",
    [
        ([pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN, unicode="")],
         ReturnState.YES, ReturnState.YES, True),
        ([pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN, unicode="")],
         ReturnState.NO, ReturnState.YES, False),
        ([pygame.event.Event(pygame.KEYDOWN, key=pygame.K_LEFT, unicode="")],
         ReturnState.NO, ReturnState.YES, None)
    ])
def test_hiscores_return(return_screen: ReturnScreen,
                         keystroke: list[pygame.event.Event],
                         initial_r_state: ReturnState,
                         expected_r_state: ReturnState,
                         return_value: bool | None) -> None:
    return_screen.return_state = initial_r_state
    output_state = return_screen.handle_keystroke_return(keystroke)
    assert output_state == return_value
    assert return_screen.return_state == expected_r_state

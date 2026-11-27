import pytest
from high_scores import HiscoresReturnState
import pygame
import time
from shared_utils import DisplayOptions, ReturnScreen


"""
Run with
uv run pytest testing/hiscores/test_render_confirm_return.py -v -s
to show individual tests (-v) and output (-s)
"""


@pytest.fixture
def renderer() -> ReturnScreen:
    pygame.init()
    screen_dims = (1280, 720)
    screen = pygame.display.set_mode(screen_dims)
    hsr = ReturnScreen(screen, DisplayOptions())
    return hsr


@pytest.mark.parametrize(
    "return_state",
    [
        (HiscoresReturnState.NO),
        (HiscoresReturnState.YES)
    ])
def test_render_leaderboard(renderer: ReturnScreen) -> None:
    renderer.render_confirm_return("return to mm")
    time.sleep(3)
    pygame.quit()

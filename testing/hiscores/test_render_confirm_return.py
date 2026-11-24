import pytest
from high_scores import HiscoresRenderer, HiscoresReturnState
import pygame
import time
from shared_utils import DisplayOptions


"""
Run with
uv run pytest testing/hiscores/test_render_confirm_return.py -v -s
to show individual tests (-v) and output (-s)
"""


@pytest.fixture
def renderer() -> HiscoresRenderer:
    pygame.init()
    screen_dims = (1280, 720)
    screen = pygame.display.set_mode(screen_dims)
    hsr = HiscoresRenderer(screen, DisplayOptions())
    return hsr


@pytest.mark.parametrize(
    "return_state",
    [
        (HiscoresReturnState.NO),
        (HiscoresReturnState.YES)
    ])
def test_render_leaderboard(renderer: HiscoresRenderer,
                            return_state: HiscoresReturnState) -> None:
    renderer.render_confirm_return(return_state)
    time.sleep(3)
    pygame.quit()

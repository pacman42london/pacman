import pytest
from high_scores import HiscoresRenderer
import pygame
import time


"""
Run with
uv run testing/hiscores/test_enter_high_scores_render.py -v -s
to show individual tests (-v) and output (-s)
"""


@pytest.fixture
def renderer() -> HiscoresRenderer:
    pygame.init()
    screen_dims = (1280, 720)
    screen = pygame.display.set_mode(screen_dims)
    hsr = HiscoresRenderer(screen, screen_dims)
    return hsr


@pytest.mark.parametrize(
    "name, score",
    [
        ("playr", 500)

    ])
def test_handle_keystroke_enter(renderer: HiscoresRenderer,
                                name: str, score: int) -> None:
    renderer.render_entry_page(name, score)
    time.sleep(3)
    pygame.quit()

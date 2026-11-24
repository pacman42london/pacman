import pytest
from high_scores import HiscoresRenderer
import pygame
import time
from shared_utils import DisplayOptions


"""
Run with
uv run pytest testing/hiscores/test_enter_high_scores_render.py -v -s
to show individual tests (-v) and output (-s)
"""


@pytest.fixture
def renderer() -> HiscoresRenderer:
    pygame.init()
    print("TETSTSTTESSUBNG")
    screen_dims = (1280, 720)
    screen = pygame.display.set_mode(screen_dims)
    hsr = HiscoresRenderer(screen, DisplayOptions())
    return hsr


@pytest.mark.parametrize(
    "name, score",
    [
        ("playr", 500)

    ])
def test_render_entry_page(renderer: HiscoresRenderer,
                           name: str, score: int) -> None:
    renderer.render_entry_page(name, score)
    time.sleep(3)
    pygame.quit()

import pytest
from high_scores import HiscoresRenderer
import pygame
from shared_utils import DisplayOptions
# import capsys


"""
Run with
uv run pytest testing/hiscores/test_enter_high_scores_render.py -v -s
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
    "name, score",
    [
        ("playr", 500)

    ])
def test_render_entry_page(renderer: HiscoresRenderer,
                           name: str, score: int) -> None:
    before = pygame.image.tobytes(renderer.screen, "RGB")
    result = renderer.render_entry_page(name, score)
    after = pygame.image.tobytes(renderer.screen, "RGB")

    assert result is None
    assert before != after

    pygame.quit()

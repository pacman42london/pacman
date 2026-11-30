import pytest
from high_scores import HiscoresRenderer
import pygame
import time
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
    render_obj = renderer.render_entry_page(name, score)
    print(render_obj)
    print(type(render_obj))
    print(dir(render_obj))
    print(renderer.__doc__)
    # out = capsys.readouterr().out
    time.sleep(3)
    pygame.quit()

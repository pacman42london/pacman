import pytest
import pygame
# import time
from shared_utils import DisplayOptions, ReturnScreen, ReturnState
import os

os.environ["SDL_VIDEODRIVER"] = "dummy"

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
    yield ReturnScreen(screen, DisplayOptions())
    pygame.quit()


@pytest.mark.parametrize(
    "return_state",
    [
        (ReturnState.NO),
        (ReturnState.YES)
    ])
def test_render_confirm_return(renderer: ReturnScreen,
                               return_state: ReturnState) -> None:
    renderer.return_state = return_state
    before = pygame.image.tobytes(renderer.screen, "RGB")
    result = renderer.render_confirm_return("return to mm")
    after = pygame.image.tobytes(renderer.screen, "RGB")

    assert result is None
    assert before != after
    # time.sleep(1) # if want to display

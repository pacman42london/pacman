from high_scores import HiscoresRenderer
from shared_utils import DisplayOptions
import pygame
import os
import pytest
import sys

os.environ["SDL_VIDEODRIVER"] = "dummy"

"""
Run with
uv run pytest testing/hiscores/test_enter_high_scores_render.py -v -s
to show individual tests (-v) and output (-s)
"""


@pytest.fixture
def drawn_text(monkeypatch: pytest.MonkeyPatch):
    module = sys.modules[HiscoresRenderer.__module__]
    real_render_text = module.render_text
    texts = []

    def check(text, *args, **kwargs):
        texts.append(str(text))
        return real_render_text(text, *args, **kwargs)

    monkeypatch.setattr(module, "render_text", check)
    return texts


@pytest.fixture(scope="module")
def renderer() -> HiscoresRenderer:
    pygame.init()
    screen_dims = (1280, 720)
    screen = pygame.display.set_mode(screen_dims)
    yield HiscoresRenderer(screen, DisplayOptions())
    pygame.quit()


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


@pytest.mark.parametrize("name, score", [("playr", 500)])
def test_entry_page_shows_score(renderer: HiscoresRenderer,
                                drawn_text: list[str],
                                name: str, score: int) -> None:
    renderer.render_entry_page(name, score)
    assert any(f"SCORE: {score}" in t for t in drawn_text)
    assert any(name in t for t in drawn_text)

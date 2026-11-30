import pytest
from high_scores import HiscoresRenderer
import pygame
from shared_utils import DisplayOptions
import os
import sys

os.environ["SDL_VIDEODRIVER"] = "dummy"

"""
Run with
uv run pytest testing/hiscores/test_render_leaderboard.py -v -s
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
    "leaderboard, page",
    [
        ([{"name": "player1", "score": 970},
          {"name": "player2", "score": 850},
          {"name": "player3", "score": 720},
          {"name": "player4", "score": 650},
          {"name": "player5", "score": 580},
          {"name": "player6", "score": 500},
          {"name": "player7", "score": 430},
          {"name": "player8", "score": 390},
          {"name": "player9", "score": 340},
          {"name": "player10", "score": 300},
          {"name": "player11", "score": 275},
          {"name": "player12", "score": 240},
          {"name": "player13", "score": 200},
          {"name": "player14", "score": 180},
          {"name": "player15", "score": 150},
          {"name": "player16", "score": 120},
          {"name": "player17", "score": 100},
          {"name": "player18", "score": 80},
          {"name": "player19", "score": 50},
          {"name": "player20", "score": 30},
          {"name": "player21", "score": 20},
          {"name": "player22", "score": 10},
          {"name": "player23", "score": 0}],
         3
         )
    ])
def test_render_leaderboard(renderer: HiscoresRenderer,
                            leaderboard: list[dict[str, str | int]],
                            page: int) -> None:
    before = pygame.image.tobytes(renderer.screen, "RGB")
    result = renderer.render_leaderboard(leaderboard, page)
    after = pygame.image.tobytes(renderer.screen, "RGB")

    assert result is None
    assert before != after


SAMPLE_LEADERBOARD = [
    {"name": f"player{i}", "score": score}
    for i, score in enumerate(
        (
            970, 850, 720, 650, 580, 500, 430, 390, 340, 300,
            275, 240, 200, 180, 150, 120, 100, 80, 50, 30,
            20, 10, 0
        ),
        start=1,
    )
]


@pytest.mark.parametrize(
    "leaderboard, page, expected_names",
    [
        pytest.param(SAMPLE_LEADERBOARD, 1,
                     ["player1", "player10"], id="page_1"),
        pytest.param(SAMPLE_LEADERBOARD, 2,
                     ["player11", "player20"], id="page_2"),
        pytest.param(SAMPLE_LEADERBOARD, 3,
                     ["player21", "player22", "player23"],
                     id="page_3_partial"),
        pytest.param([], 1, [], id="empty_leaderboard"),
    ],
)
def test_leaderboard_text(
    renderer: HiscoresRenderer,
    drawn_text: list[str],
    leaderboard: list[dict[str, int | str]],
    page: int,
    expected_names: list[str],
) -> None:
    renderer.render_leaderboard(leaderboard, page)

    for expected_name in expected_names:
        assert any(expected_name in t for t in
                   drawn_text), f"Expected '{expected_name}' on page {page}"

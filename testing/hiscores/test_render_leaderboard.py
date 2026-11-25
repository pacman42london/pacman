import pytest
from high_scores import HiscoresRenderer
import pygame
import time
from shared_utils import DisplayOptions


"""
Run with
uv run pytest testing/hiscores/test_render_leaderboard.py -v -s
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
    renderer.render_leaderboard(leaderboard, page)
    time.sleep(3)
    pygame.quit()

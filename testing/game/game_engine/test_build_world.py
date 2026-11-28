import pytest
from preprocessors import MazeGenerator, MazeAdapter
from game import build_world, Grid, World


"""
Run with
uv run pytest testing/game/game_engine/test_build_world.py -v -s
to show individual tests (-v) and output (-s)
"""


@pytest.fixture
def engine() -> World:
    return build_world(config, 1)


@pytest.mark.parametrize(
    "config",
    [
        ([("play1", 100),
          ("play2", 200)]),
        ([("play3", 340),
          ("play4", 0),
          ("play5", 90),
          ("play6", 970),
          ("play7", 260),
          ("play8", 480),
          ("play9", 805),
          ("play10", 620)])
    ])
def test_save_and_sort(engine: HiscoresEngine,
                       scores: list[tuple[str, int]]) -> None:
    for score in scores:
        engine.save_score(score[0], score[1])
    print(engine.hiscores)
    engine.sort_scores()
    print(engine.hiscores)

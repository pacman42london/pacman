import pytest
from high_scores import HiscoresEngine


"""
Run with
uv run pytest testing/hiscores/save_and_sort_hiscores.py -v -s
to show individual tests (-v) and output (-s)
"""


@pytest.fixture
def engine() -> HiscoresEngine:
    hse = HiscoresEngine("hiscores_test.json")
    return hse


@pytest.mark.parametrize(
    "scores",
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

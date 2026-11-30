import pytest
from high_scores import HiscoresEngine


"""
Run with
uv run pytest testing/hiscores/test_parse_hiscores_file.py -v -s
to show individual tests (-v) and output (-s)
"""


@pytest.fixture
def engine() -> HiscoresEngine:
    hse = HiscoresEngine("test/hiscores/hiscores_test1.json")
    return hse


@pytest.mark.parametrize(
    "test_file, expected",
    [
        ("testing/hiscores/hiscores_test1.json", "accepted"),
        ("testing/hiscores/hiscores_test2.json", "accepted"),
        ("testing/hiscores/hiscores_test3.json", "Empty list"),
        ("testing/hiscores/hiscores_test4.json", "accepted"),
        ("testing/hiscores/hiscores_test5.json", "Zero"),
        ("testing/hiscores/hiscores_test8.json", "FileNotFound"),
        ("testing/hiscores/hiscores_test6.json", "JSON Error"),
        ("testing/hiscores/hiscores_test7.json", "Validation Error"),
    ])
def test_render_leaderboard(test_file: str, expected: str) -> None:
    hse = HiscoresEngine(test_file)
    assert isinstance(hse.hiscores, list)
    if expected == "accepted":
        assert len(hse.hiscores) > 0, f"Expected non-empty list for {
            test_file}"
    else:
        assert hse.hiscores == [], f"Expected empty list for {expected}, got {
            hse.hiscores}"

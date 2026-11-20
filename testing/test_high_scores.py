import pytest
from high_scores import HiscoresEngine, HiscoresState
import pygame


"""
Run with
uv run pytest testing/test_high_scores.py -v -s
to show individual tests (-v) and output (-s)
"""


@pytest.fixture
def engine() -> HiscoresEngine:
    hse = HiscoresEngine("hiscores.json")
    hse.current_name = ""
    hse.enter_new_score(500)
    return hse


@pytest.mark.parametrize(
    "character, expected_name, expected_state",
    [
        ([pygame.event.Event(pygame.KEYDOWN, key=pygame.K_a, unicode="a")],
         "a", HiscoresState.ENTER_SCORE),
        ([pygame.event.Event(pygame.KEYDOWN, key=pygame.K_z, unicode="z")],
         "z", HiscoresState.ENTER_SCORE),
        ([pygame.event.Event(pygame.KEYDOWN, key=pygame.K_1, unicode="1")],
         "1", HiscoresState.ENTER_SCORE),
        ([pygame.event.Event(pygame.KEYDOWN, key=pygame.K_EXCLAIM,
                             unicode="!")], "", HiscoresState.ENTER_SCORE),
        ([pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE,
                             unicode=" ")], "", HiscoresState.ENTER_SCORE),
        ([pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN,
                             unicode="")], "", HiscoresState.VIEW_HISCORES),
        ([pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE, unicode="")],
         "", HiscoresState.CONFIRM_RETURN)
    ])
def test_handle_keystroke_enter(engine: HiscoresEngine,
                                character: list[pygame.event.Event],
                                expected_name: str,
                                expected_state: HiscoresState) -> None:
    output_state = engine.handle_keystroke_enter(character)
    print("\nActual: ", engine.current_name, output_state,
          "\nExpected: ", expected_name, expected_state)
    assert engine.current_name == expected_name
    assert output_state == expected_state

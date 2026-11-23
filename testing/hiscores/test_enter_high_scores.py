import pytest
from high_scores import HiscoresEngine, HiscoresState
import pygame


"""
Run with
uv run pytest testing/hiscores/test_enter_high_scores.py -v -s
to show individual tests (-v) and output (-s)
"""


@pytest.fixture
def engine() -> HiscoresEngine:
    hse = HiscoresEngine("hiscores_test.json")
    hse.parse_hiscores_file()
    hse.enter_new_score(500)
    return hse


@pytest.mark.parametrize(
    "current_name, character, expected_name, expected_state",
    [
        ("play",
         [pygame.event.Event(pygame.KEYDOWN, key=pygame.K_a, unicode="a")],
         "playa", HiscoresState.ENTER_SCORE),
        ("playa",
         [pygame.event.Event(pygame.KEYDOWN, key=pygame.K_z, unicode="z")],
         "playa", HiscoresState.ENTER_SCORE),
        ("",
         [pygame.event.Event(pygame.KEYDOWN, key=pygame.K_1, unicode="1")],
         "1", HiscoresState.ENTER_SCORE),
        ("play",
         [pygame.event.Event(pygame.KEYDOWN, key=pygame.K_EXCLAIM,
                             unicode="!")], "play",
         HiscoresState.ENTER_SCORE),
        ("play",
         [pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE,
                             unicode=" ")], "play",
         HiscoresState.ENTER_SCORE),
        ("play1",
         [pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN,
                             unicode="")], "play1",
         HiscoresState.VIEW_HISCORES),
        ("play2",
         [pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN,
                             unicode="")], "play2",
         HiscoresState.VIEW_HISCORES),
        ("",
         [pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN,
                             unicode="")], "",
         HiscoresState.ENTER_SCORE),
        ("play",
         [pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE, unicode="")],
         "play", HiscoresState.CONFIRM_RETURN),
        ("play", [pygame.event.Event(pygame.KEYDOWN, key=pygame.K_BACKSPACE,
                                     unicode="")], "pla",
         HiscoresState.ENTER_SCORE)
    ])
def test_handle_keystroke_enter(engine: HiscoresEngine,
                                current_name: str,
                                character: list[pygame.event.Event],
                                expected_name: str,
                                expected_state: HiscoresState) -> None:
    engine.current_name = current_name
    output_state = engine.handle_keystroke_enter(character)
    print("\nInitial name: ", current_name)
    print("Key pressed: ", character[0])
    print("Actual: ", engine.current_name, output_state,
          "\nExpected: ", expected_name, expected_state)
    assert engine.current_name == expected_name
    assert output_state == expected_state

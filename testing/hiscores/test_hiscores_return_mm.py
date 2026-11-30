import pytest
from high_scores import HiscoresEngine, HiscoresState, HiscoresReturnState
import pygame


"""
Run with
uv run pytest testing/hiscores/test_hiscores_return_mm.py -v -s
to show individual tests (-v) and output (-s)
"""


@pytest.fixture
def engine() -> HiscoresEngine:
    hse = HiscoresEngine("hiscores_test.json")
    hse.enter_new_score(500)
    return hse


@pytest.mark.parametrize(
    "key, initial_r_state, expected_r_state, expected_hs_state",
    [
        ([pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN, unicode="")],
         HiscoresReturnState.NO,
         HiscoresReturnState.YES,
         HiscoresState.ENTER_SCORE),
        ([pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN, unicode="")],
         HiscoresReturnState.YES,
         HiscoresReturnState.YES,
         HiscoresState.RETURN_TO_MM),
        ([pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RIGHT, unicode="")],
         HiscoresReturnState.YES,
         HiscoresReturnState.NO,
         HiscoresState.CONFIRM_RETURN),
        ([pygame.event.Event(pygame.KEYDOWN, key=pygame.K_LEFT, unicode="")],
         HiscoresReturnState.NO,
         HiscoresReturnState.YES,
         HiscoresState.CONFIRM_RETURN),
        ([pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RIGHT, unicode="")],
         HiscoresReturnState.NO,
         HiscoresReturnState.NO,
         HiscoresState.CONFIRM_RETURN)
    ])
def test_handle_keystroke_enter(engine: HiscoresEngine,
                                key: list[pygame.event.Event],
                                initial_r_state: HiscoresReturnState,
                                expected_r_state: HiscoresReturnState,
                                expected_hs_state: HiscoresState) -> None:
    engine.state = HiscoresState.CONFIRM_RETURN
    engine.return_state = initial_r_state
    output_state = engine.handle_keystroke_return_to_mm(key)
    print("\nInitial state: ", initial_r_state)
    print("Key pressed: ", key[0])
    print("Actual: ", engine.return_state, output_state,
          "\nExpected: ", expected_r_state, expected_hs_state)
    assert engine.return_state == expected_r_state
    assert output_state == expected_hs_state

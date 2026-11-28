import pytest
from preprocessors import MazeGenerator, MazeAdapter, Parser
from game import build_world, Grid, World, Player, Ghost, Direction, PERSONALITY_TARGETS, GameState, update, Session


"""
Run with
uv run pytest testing/game/game_engine/test_build_world.py -v -s
to show individual tests (-v) and output (-s)
"""
CONFIG_PATH = "testing/game/game_engine/test_config.json"

@pytest.fixture(scope="module")
def config():
    return Parser().parse_config(CONFIG_PATH)

@pytest.fixture
def world(config):
    return build_world(config, 2)

@pytest.fixture
def session(world):
    return Session(world, GameState.PLAYING)


def test_game_over_when_no_time_left(session):
    session.world.time_left = 0.1
    update(session, 1.0)
    assert session.world.time_left <= 0
    assert session.state is GameState.PLAYING
    update(session, 1.0)
    assert session.state is GameState.GAME_OVER

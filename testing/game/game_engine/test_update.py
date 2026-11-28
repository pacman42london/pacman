import pytest
from preprocessors import MazeGenerator, MazeAdapter, Parser
from game import build_world, Grid, World, Player, Ghost, Direction, PERSONALITY_TARGETS, GameState, update, Session, GhostMode

"""
Run with
uv run pytest testing/game/game_engine/test_build_world.py -v -s
to show individual tests (-v) and output (-s)
"""
CONFIG_PATH = "testing/game/game_engine/test_config.json"
DT = 0.01

@pytest.fixture(scope="module")
def config():
    return Parser().parse_config(CONFIG_PATH)

@pytest.fixture
def world(config):
    return build_world(config, 2)

@pytest.fixture
def session(world):
    return Session(world, GameState.PLAYING)

@pytest.fixture
def step_player(mocker):
    return mocker.patch("game.game_engine.step_player")

@pytest.fixture
def step_ghost(mocker):
    return mocker.patch("game.game_engine.step_ghost")

def test_game_over_when_no_time_left(session, step_player, step_ghost):
    session.world.time_left = 0.1
    update(session, 1.0)
    assert session.world.time_left <= 0
    assert session.state is GameState.PLAYING
    update(session, 1.0)
    assert session.state is GameState.GAME_OVER

def test_ghost_exposed_time_out(session, step_player, step_ghost):
    ghost = session.world.ghosts[3]
    ghost.mode = GhostMode.EXPOSED
    ghost.exposed_left = DT / 2
    ghost.move_interval = 99
    update(session, DT)
    assert ghost.mode is GhostMode.CHASE
    assert ghost.move_interval == ghost.base_move_interval

def test_eaten_ghost_respawns(session, step_player, step_ghost):
    ghost = session.world.ghosts[2]
    ghost.mode = GhostMode.EATEN
    ghost.respawn_left = DT / 2
    update(session, DT)
    assert ghost.mode == GhostMode.CHASE

def test_mixed_ghosts_modes(session, step_player, step_ghost):
    g = session.world.ghosts
    g[0].mode, g[0].respawn_left = GhostMode.EATEN, DT / 2
    g[1].mode, g[1].respawn_left = GhostMode.EATEN, 5.0
    g[2].mode, g[2].exposed_left = GhostMode.EXPOSED, DT / 2
    g[3].mode, g[3].exposed_left = GhostMode.EXPOSED, 5.0
    update(session, DT)
    assert [x.mode for x in g] == [
            GhostMode.CHASE, GhostMode.EATEN, GhostMode.CHASE, GhostMode.EXPOSED,
            ]

def test_player_steps_once_per_interval(session, step_player, step_ghost):
    player = session.world.player
    player.acc = player.move_interval * 2.5
    update(session, 0)
    assert step_player.call_count == 2
    assert player.acc == pytest.approx(player.move_interval * 0.5)

def test_nothing_ticks_when_not_playing(session, step_player, step_ghost):
    session.state = GameState.PAUSED
    session.world.time_left = 10.0
    update(session, DT)

    assert session.world.time_left == 10.0
    step_player.assert_not_called()

import pytest
from preprocessors import MazeGenerator, MazeAdapter, Parser
from game import build_world, Grid, World, Player, Ghost, Direction, PERSONALITY_TARGETS


"""
Run with
uv run pytest testing/game/game_engine/test_build_world.py -v -s
to show individual tests (-v) and output (-s)
"""
CONFIG_PATH = "testing/game/game_engine/test_config.json"
SPAWN = (7, 6)
CORNERS = {(0, 0), (15, 0), (0, 11), (15, 11)}

@pytest.fixture
def config():
    return Parser().parse_config(CONFIG_PATH)

@pytest.fixture
def world(config):
    return build_world(config, 2)


def test_player_starts_at_spawn(world):
    assert world.player.cell == SPAWN
    assert world.player.prev_cell == SPAWN
    assert world.player.direction is Direction.WEST

def test_one_ghost_per_personality(world):
    assert len(world.ghosts) == len(PERSONALITY_TARGETS)
    assert {g.personality for g in world.ghosts} == set(PERSONALITY_TARGETS)

def test_ghosts_start_at_home_in_corners(world):
    assert {g.home for g in world.ghosts} == CORNERS
    for g in world.ghosts:
        assert g.cell == g.prev_cell == g.home

def test_super_pacgums_are_the_corners(world):
    assert world.super_pacgums == CORNERS

def test_pacgums_placement(world):
    assert SPAWN not in world.pacgums
    assert world.pacgums.isdisjoint(world.super_pacgums)

def test_scoring_timer_come_from_config(world, config):
    d = dict(config)
    level_dict = {l.level: l for l in d["levels"]}
    assert world.pt_per_pacgum == level_dict[2].points_per_pacgum
    assert world.pt_per_s_pacgum == level_dict[2].points_per_super_pacgum
    assert world.time_left == d["level_max_time"]
    assert world.level_score == 0

@pytest.mark.parametrize("level", [1, 2, 3])
def test_level_is_passed(config, level):
    assert build_world(config, level).level == level

@pytest.mark.parametrize("bad_level", [-1, 0, 9999])
def test_reject_invalid_level(config, capsys, bad_level):
    world = build_world(config, bad_level)
    out = capsys.readouterr().out
    assert "not listed in the config" in out
    default = config.levels[-1]
    assert world.pt_per_pacgum == default.points_per_pacgum
    assert world.pt_per_s_pacgum == default.points_per_super_pacgum

"""
def test_show_config(config):
    level_dict = {l.level: l for l in dict(config)["levels"]}
    print(level_dict.get(2))
    print(type(config))
"""

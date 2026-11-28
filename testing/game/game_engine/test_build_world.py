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




"""
if __name__ == "__main__":
    print(f"WORLD 1: {world}\n")
    print(f"WORLD 2: {build_world(config, 2)}")
"""

from preprocessors import MazeGenerator, MazeAdapter
from engine import Direction, Grid, Ghost, Player, World, build_world
from .debug_view import render

grid = Grid(MazeAdapter().output_maze_walls(MazeGenerator(
    size=(16, 12),
    seed=42).maze))

spawn = (7, 5)
corners = [(0, 0), (15, 0), (0, 11), (15, 11)]
world = World(
    grid=grid,
    player=Player(spawn, spawn, Direction.WEST, 0.25, 0.0),
    ghosts=[Ghost(c, c, Direction.NORTH, 0.3, 0.0, home=c) for c in corners],
    pellets=set(),
    super_pellets=set(corners),
    time_left=90.0,
)
print(render(world))
print()
print()
print(render(build_world((16, 12), 42)))

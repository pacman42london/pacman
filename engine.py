from session import Grid, Direction
from state import Ghost, Player, World
from mazegenerator import MazeGenerator
from mazeadapter import MazeAdapter


def nearest_target(grid: Grid,
                   target: tuple[int, int]) -> tuple[int, int]:
    cx, cy = target
    best_cell = target
    best_dist = grid.width + grid.height
    for y in range(grid.height):
        for x in range(grid.width):
            if grid.is_sealed(x, y):
                continue
            dist = abs(x - cx) + abs(y - cy)
            if dist < best_dist:
                best_dist = dist
                best_cell = (x, y)
    return best_cell


def find_spawn(grid: Grid) -> tuple[int, int]:
    return nearest_target(grid, (grid.width // 2, grid.height // 2))


def find_corners(grid: Grid) -> list[tuple[int, int]]:
    w, h = grid.width - 1, grid.height - 1
    return [nearest_target(grid, c) for c in [(0, 0), (w, 0), (0, h), (w, h)]]


def pellets_placement(grid: Grid,
                      corners: list,
                      spawn: tuple) -> set[tuple[int, int]]:
    placement = set()
    for y in range(grid.height):
        for x in range(grid.width):
            if grid.is_sealed(x, y) or ((x, y) in corners) or (x, y) == spawn:
                continue
            placement.add((x, y))
    return placement


def build_world(size: tuple[int, int], seed: int) -> World:
    maze_gen = MazeGenerator(size=size, seed=seed)
    grid = Grid(MazeAdapter().output_maze_walls(maze_gen.maze))
    spawn = find_spawn(grid)
    corners = find_corners(grid)
    player = Player(spawn, spawn, Direction.WEST, 0.25, 0.0)
    ghosts = [Ghost(c, c, Direction.NORTH, 0.3, 0.0, home=c) for c in corners]
    super_pellets = set(corners)
    pellets = pellets_placement(grid, corners, spawn)
    return World(
            grid=grid,
            player=player,
            ghosts=ghosts,
            pellets=pellets,
            super_pellets=super_pellets,
            time_left=90.0)

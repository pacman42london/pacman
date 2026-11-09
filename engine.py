from session import Grid, Direction
from state import Ghost, Player, World
from mazegenerator import MazeGenerator
from mazeadapter import MazeAdapter


def find_spawn(grid: Grid) -> tuple[int, int]:
    cx, cy = grid.width // 2, grid.height // 2
    best_cell = (0, 0)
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


def find_corners(grid: Grid) -> list[tuple[int, int]]:
    cx = grid.width - 1
    cy = grid.height - 1
    return [(0, 0), (cx, 0), (0, cy), (cx, cy)]


def generate_pellets(grid: Grid,
                     corners: list,
                     spawn: tuple) -> list[tuple[int, int]]:
    placement = []
    for y in range(grid.height):
        for x in range(grid.width):
            if grid.is_sealed(x, y) or ((x, y) in corners) or (x, y) is spawn:
                continue
            placement.append((x, y))
    return placement


def build_world() -> World:
    grid = Grid(MazeAdapter().output_maze_walls(MazeGenerator(size=(16, 12),
                                                              seed=42).maze))
    spawn = find_spawn(grid)
    corners = find_corners(grid)
    player = Player(spawn, spawn, Direction.WEST, 0.25, 0.0)
    ghosts = [Ghost(c, c, Direction.NORTH, 0.3, 0.0, home=c) for c in corners]
    super_pellets = set(corners)
    pellets = set(generate_pellets(grid, corners, spawn))
    return World(
            grid=grid,
            player=player,
            ghosts=ghosts,
            pellets=pellets,
            super_pellets=super_pellets,
            time_left=90.0)

from session import Grid
"""
from state import Ghost, Player, World
from mazegenerator import MazeGenerator
from mazeadapter import MazeAdapter
"""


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

from dataclasses import dataclass
from enum import Enum
from preprocessors import Maze


class Direction(Enum):
    NORTH = (0, -1)
    SOUTH = (0, 1)
    EAST = (1, 0)
    WEST = (-1, 0)

    @property
    def dx(self) -> int:
        return self.value[0]

    @property
    def dy(self) -> int:
        return self.value[1]

    def apply(self, cell: tuple[int, int]) -> tuple[int, int]:
        dx, dy = self.value
        return (cell[0] + dx, cell[1] + dy)


@dataclass(frozen=True)
class Grid:
    maze: Maze

    @property
    def width(self) -> int:
        return self.maze.width

    @property
    def height(self) -> int:
        return self.maze.height

    def can_move(self, x: int, y: int, d: Direction) -> bool:
        c = self.maze.cells[y][x]
        return not {Direction.NORTH: c.north, Direction.EAST: c.east,
                    Direction.SOUTH: c.south, Direction.WEST: c.west}[d]

    def is_sealed(self, x: int, y: int) -> bool:
        c = self.maze.cells[y][x]
        return c.north and c.east and c.south and c.west

    def reachable_from(self, start: tuple[int, int]) -> set[tuple[int, int]]:
        seen, todo = {start}, [start]
        while todo:
            x, y = todo.pop()
            for d in Direction:
                nxt = (x + d.dx, y + d.dy)
                if self.can_move(x, y, d) and nxt not in seen:
                    seen.add(nxt)
                    todo.append(nxt)

        return seen

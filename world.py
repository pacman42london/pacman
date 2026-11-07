from dataclasses import dataclass, field


@dataclass(frozen=True, slots=True)
class Cell:
    north: bool
    east: bool
    south: bool
    west: bool


@dataclass(frozen=True, slots=True)
class Maze:
    cells: list[list[Cell]]
    width: int = field(init=False)
    height: int = field(init=False)

    def __post_init__(self):
        object.__setattr__(self, "width", len(self.cells[0]))
        object.__setattr__(self, "height", len(self.cells))

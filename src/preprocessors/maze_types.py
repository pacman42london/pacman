from dataclasses import dataclass, field


@dataclass(frozen=True, slots=True)
class Cell:
    """
    Represents walls of one cell of maze.

    Attributes:
        north: Whether the cell has a northern wall.
        east: Whether the cell has an eastern wall.
        south: Whether the cell has a southern wall.
        west: Whether the cell has a western wall.
    """

    north: bool
    east: bool
    south: bool
    west: bool


@dataclass(frozen=True, slots=True)
class Maze:
    """
    Represents all the cells and therefore walls of maze.

    Attributes:
        cells: 2D list of Cell objects of the maze.
        width: Width of the maze in number of cells.
        height: Height of the maze in number of cells.
    """

    cells: list[list[Cell]]
    width: int = field(init=False)
    height: int = field(init=False)

    def __post_init__(self) -> None:
        """
        Sets width and height using dimensions of 2D array of cells.
        """

        object.__setattr__(self, "width", len(self.cells[0]))
        object.__setattr__(self, "height", len(self.cells))

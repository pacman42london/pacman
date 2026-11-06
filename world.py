class Cell:

    def __init__(self, walls: list[bool]) -> None:
        self.north = walls[0]
        self.east = walls[1]
        self.south = walls[2]
        self.west = walls[3]


class Maze:

    def __init__(self, maze_cells: list[list[Cell]]) -> None:
        self.cells = maze_cells
        self.width = len(maze_cells[0])
        self.height = len(maze_cells)

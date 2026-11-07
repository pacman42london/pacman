from world import Cell, Maze


class MazeAdapter:

    def output_maze_walls(self, maze_grid: list[list[int]]) -> Maze:
        """
        Converts wall representation from int to list of bools,
        creates cells and maze
        """
        maze_walls = []

        if len(maze_grid) == 0:
            raise ValueError("Invalid maze. Can't have empty maze.")

        row_0_len = len(maze_grid[0])
        if row_0_len == 0:
            raise ValueError("Invalid maze. Can't have empty row.")

        for row in maze_grid:
            row_walls = []
            if len(row) != row_0_len:
                raise ValueError("Invalid maze."
                                 "All rows must be the same length.")

            for cell in row:
                if (isinstance(cell, int) and
                        not isinstance(cell, bool)
                        and (cell < 0 or cell > 15)):
                    raise ValueError("Invalid maze."
                                     "Cell walls value must be 0-15.")

                binary = bin(cell)[2:]
                if len(binary) < 4:
                    # make sure there are enough digits to represent 4 walls
                    binary = (4 - len(binary)) * '0' + binary

                # convert to [north, east, south, west] list of bools
                walls_bool = [bool(int(digit)) for digit in binary[::-1]]
                row_walls.append(Cell(
                    walls_bool[0],
                    walls_bool[1],
                    walls_bool[2],
                    walls_bool[3]))

            maze_walls.append(row_walls)

        return Maze(maze_walls)


if __name__ == "__main__":
    from mazegenerator import MazeGenerator

    maze_gen = MazeGenerator(size=(5, 5), seed=1)
    maze_grid = maze_gen.maze
    # print(maze_grid)

    mazeadapter = MazeAdapter()
    maze = mazeadapter.output_maze_walls(maze_grid)
    walls = [
        [[cell.north, cell.east, cell.south, cell.west] for cell in row]
        for row in maze.cells
    ]
    print(maze)

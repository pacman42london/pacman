from world import Cell, Maze


class MazeAdapter:

    def output_maze_walls(self, maze_grid: list[list[int]]) -> Maze:
        """
        Converts wall representation from int to list of bools,
        creates cells and maze
        """
        maze_walls = []
        for row in maze_grid:
            row_walls = []
            for cell in row:
                binary = bin(cell)[2:]
                if len(binary) < 4:
                    # make sure there are enough digits to represent 4 walls
                    binary = (4 - len(binary)) * '0' + binary
                # convert to [north, east, south, west] list of bools
                walls_bool = [bool(int(digit)) for digit in binary[::-1]]
                row_walls.append(Cell(walls_bool))
            maze_walls.append(row_walls)

        return Maze(maze_walls)


if __name__ == "__main__":
    from mazegenerator import MazeGenerator

    maze_gen = MazeGenerator(size=(8, 8))
    maze_grid = maze_gen.maze
    # print(maze_grid)

    mazeadapter = MazeAdapter()
    maze = mazeadapter.output_maze_walls(maze_grid)
    walls = [
        [[cell.north, cell.east, cell.south, cell.west] for cell in row]
        for row in maze.cells
    ]
    print("Maze walls:")
    for row in walls:
        print(row)

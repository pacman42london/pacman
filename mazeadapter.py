from mazegenerator import MazeGenerator

maze_gen = MazeGenerator(size=(20, 20))
maze_grid = maze_gen.maze
# print(maze_grid)

for row in maze_grid:
    for cell in row:
        print(cell)
        # convert to [north, east, south, west]
        print(f"Binary: {bin(cell)}")



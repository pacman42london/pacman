from mazegenerator import MazeGenerator

# Create a simple 20x20 maze
maze_gen = MazeGenerator(size=(5, 5))

# Get the maze structure
maze_grid = maze_gen.maze
shortest_path = maze_gen.shortest_path

print(f"Maze dimensions: {len(maze_grid[0])}x{len(maze_grid)}")
print(f"Entry: {maze_gen.maze_entry}, Exit: {maze_gen.maze_exit}")
if isinstance(shortest_path, str):
    print(f"Shortest path length: {len(shortest_path)}")

print(f"Maze: \n {maze_gen.maze}")

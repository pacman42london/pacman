if __name__ == "__main__":
    from mazegenerator import MazeGenerator
    from preprocessors import MazeAdapter
    from .renderer import DisplayManager
    from engine import (Session, Grid, World,
                        Player, Direction, Ghost, GameState)

    maze_gen = MazeGenerator(size=(16, 12), seed=1)
    maze_grid = maze_gen.maze
    # print(maze_grid)

    mazeadapter = MazeAdapter()
    maze = mazeadapter.output_maze_walls(maze_grid)
    walls = [
        [[cell.north, cell.east, cell.south, cell.west] for cell in row]
        for row in maze.cells
    ]
    maze_width = 16
    maze_height = 12
    pacgums = [(i, j) for i in range(maze_width) for j in range(maze_height)]
    grid = Grid(MazeAdapter().output_maze_walls(MazeGenerator(
        size=(maze_width, maze_height),
        seed=42).maze))
    spawn = (7, 5)
    corners = [(0, 0), (15, 0), (0, 11), (15, 11)]

    world = World(
        grid=grid,
        player=Player(spawn, spawn, Direction.WEST, 0.25, 0.0),
        ghosts=[Ghost(c, c, Direction.NORTH, 0.3, 0.0, home=c)
                for c in corners],
        pacgums=set(pacgums) - set(corners),
        super_pacgums=set(corners),
        time_left=90.0,
        pt_per_pacgum=10,
        pt_per_s_pacgum=50,
        pt_per_ghost=[200, 200, 200, 200]
        )
    session = Session(state=GameState.PLAYING, world=world)
    dm = DisplayManager()
    dm.render(session, "menu", "hiscores")

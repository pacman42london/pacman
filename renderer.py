import pygame
from world import Cell
import time
from state import GameState
from session import Grid


class DisplayManager:
    """
    Responsible for overall display management and selecting relevant renderer
    """

    def __init__(self) -> None:
        self.screen_width = 1280
        self.screen_height = 720
        self.menu = MenuRenderer()
        self.game = GameRenderer()
        self.hiscores = HiscoresRenderer()

    def render(self, game_state: GameState, grid: Grid,
               menu: str, hiscores: str) -> None:
        #  Change grid to world
        """
        Selects relevant renderer
        """
        if game_state == GameState.PLAYING:
            self.game.setup_maze(grid,
                                 (self.screen_width, self.screen_height))
            self.game.render_game()


class GameRenderer:
    """
    Responsible for rendering each game level
    """

    def __init__(self) -> None:
        pass

    def setup_maze(self, grid: Grid,
                   screen_dimensions: tuple[int, int]
                   ) -> None:
        self.grid = grid
        self.maze = grid.maze
        self.maze_width = len(self.maze.cells)
        self.maze_height = len(self.maze.cells[0])
        self.screen_width = screen_dimensions[0]
        self.screen_height = screen_dimensions[1]
        self.cell_width = screen_dimensions[0] / (self.maze_width + 2)
        self.cell_height = screen_dimensions[1] / (self.maze_height + 2)

    def xy_to_screen(self, x: float, y: float) -> tuple[float, float]:
        """
        Converts graph x, y coordinates to screen x, y coordinates.
        """
        x_screen = (x + 1) * (
            self.screen_width / (self.maze_width + 2))
        y_screen = (y + 1) * (
            self.screen_height / (self.maze_height + 2))

        return (x_screen, y_screen)

    def render_game(self) -> None:
        pygame.init()
        self.screen = pygame.display.set_mode(
            (self.screen_width, self.screen_height))
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 16)
        self.draw_maze()
        start = time.time()
        pygame.display.flip()
        while time.time() < start + 60:
            self.draw_chars()
        pygame.quit()

    def draw_cell(self, cell: Cell, cell_x: int, cell_y: int) -> None:
        """
        Draws a single cell
        """
        line_width = 5
        x_screen, y_screen = self.xy_to_screen(cell_x, cell_y)
        rects = {
            "north": pygame.Rect(x_screen, y_screen,
                                 self.cell_width, line_width),
            "east": pygame.Rect(x_screen + self.cell_width, y_screen,
                                line_width, self.cell_height),
            "south": pygame.Rect(x_screen, y_screen + self.cell_height,
                                 self.cell_width, line_width),
            "west": pygame.Rect(x_screen, y_screen,
                                line_width, self.cell_height)
        }
        if cell.north:
            pygame.draw.rect(self.screen, 'white', rects['north'])
        if cell.east:
            pygame.draw.rect(self.screen, 'white', rects['east'])
        if cell.south:
            pygame.draw.rect(self.screen, 'white', rects['south'])
        if cell.west:
            pygame.draw.rect(self.screen, 'white', rects['west'])

    def draw_maze(self) -> None:
        """
        Draws maze
        """
        for y, row in enumerate(self.maze.cells):
            for x, cell in enumerate(row):
                self.draw_cell(cell, x, y)
                if not self.grid.is_sealed(x, y):
                    if ((x == 0 and y == 0)
                        or (x == self.maze_width - 1 and y == 0)
                        or (x == 0 and y == self.maze_height - 1)
                        or (x == self.maze_width - 1
                            and y == self.maze_height - 1)):
                        self.draw_pellet(x, y, 8)
                        # add is_corner to grid?
                    else:
                        self.draw_pellet(x, y, 4)

    def draw_pellet(self, x: float, y: float, size: int) -> None:
        """
        Draws pellet
        """
        x_screen, y_screen = self.xy_to_screen(x + 0.5, y + 0.5)
        centre = pygame.Vector2(x_screen, y_screen)
        pygame.draw.circle(self.screen, 'yellow', centre, size)

    def draw_ghosts(self) -> None:
        pass

    def draw_chars(self) -> None:
        pass


class MenuRenderer:
    """
    Responsible for rendering main menu, pause menu etc
    """


class HiscoresRenderer:
    """
    Responsible for rendering high scores, leaderboard etc
    """


if __name__ == "__main__":
    from mazegenerator import MazeGenerator
    from mazeadapter import MazeAdapter

    maze_gen = MazeGenerator(size=(16, 16), seed=1)
    maze_grid = maze_gen.maze
    # print(maze_grid)

    mazeadapter = MazeAdapter()
    maze = mazeadapter.output_maze_walls(maze_grid)
    walls = [
        [[cell.north, cell.east, cell.south, cell.west] for cell in row]
        for row in maze.cells
    ]

    grid = Grid(maze)
    # world = World(grid,
    #               Player(),
    #               [Ghost()],
    #               {(0, 1), (0, 2)},
    #               {(0, 0)},
    #               5.0)
    dm = DisplayManager()
    dm.render(GameState.PLAYING, grid, "menu", "hiscores")

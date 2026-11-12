import pygame
from preprocessors import Cell
import time
from engine import Session, GameState, World
import sys


class DisplayManager:
    """
    Responsible for overall display management and selecting relevant renderer
    """

    def __init__(self) -> None:
        self.screen_width = 1280
        self.screen_height = 720
        pygame.init()
        self.screen = pygame.display.set_mode(
            (self.screen_width, self.screen_height))
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 16)
        self.menu = MenuRenderer()
        self.game = GameRenderer(self.screen,
                                 (self.screen_width, self.screen_height))
        self.hiscores = HiscoresRenderer()

    def render(self, session: Session,
               menu: str, hiscores: str) -> None:
        #  Change grid to world
        """
        Selects relevant renderer
        """
        if session.state == GameState.PLAYING:
            self.game.setup_maze(session.world)
            self.game.render_game()
        time.sleep(1/24)
        if session.state == GameState.MENU:
            pygame.quit()
            sys.exit()


class GameRenderer:
    """
    Responsible for rendering each game level
    """

    def __init__(self, screen: pygame.Surface,
                 screen_dimensions: tuple[int, int]) -> None:
        self.screen = screen
        self.screen_width = screen_dimensions[0]
        self.screen_height = screen_dimensions[1]

    def setup_maze(self, world: World) -> None:
        self.world = world
        self.grid = world.grid
        self.maze = world.grid.maze
        self.maze_width = len(self.maze.cells[0])
        self.maze_height = len(self.maze.cells)
        self.cell_width = self.screen_width / (self.maze_width + 2)
        self.cell_height = self.screen_height / (self.maze_height + 2)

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
        self.screen.fill("black")
        self.draw_maze()
        self.draw_ghosts()
        self.draw_char()
        self.draw_all_pellets()
        pygame.display.flip()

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

    def draw_all_pellets(self) -> None:
        for pellet in self.world.pellets:
            self.draw_pellet(pellet, 4)
        for super_pellet in self.world.super_pellets:
            self.draw_pellet(super_pellet, 8)

    def draw_pellet(self, pellet_coords: tuple[int, int], size: int) -> None:
        """
        Draws pellet
        """
        x_screen, y_screen = self.xy_to_screen(
            pellet_coords[0] + 0.5, pellet_coords[1] + 0.5)
        centre = pygame.Vector2(x_screen, y_screen)
        pygame.draw.circle(self.screen, 'white', centre, size)

    def draw_ghosts(self) -> None:
        for ghost in self.world.ghosts:
            x_screen, y_screen = self.xy_to_screen(
                ghost.cell[0] + 0.5, ghost.cell[1] + 0.5)
            centre = pygame.Vector2(x_screen, y_screen)
            pygame.draw.circle(self.screen, 'red', centre, 14)

    def draw_char(self) -> None:
        x_screen, y_screen = self.xy_to_screen(
            self.world.player.cell[0] + 0.5, self.world.player.cell[1] + 0.5)
        centre = pygame.Vector2(x_screen, y_screen)
        pygame.draw.circle(self.screen, 'yellow', centre, 14)


class MenuRenderer:
    """
    Responsible for rendering main menu, pause menu etc
    """


class HiscoresRenderer:
    """
    Responsible for rendering high scores, leaderboard etc
    """

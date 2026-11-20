import pygame
from preprocessors import Cell
from .state import Player, Ghost, World, Session
from .session import Direction
import time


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
        self.hub_font = pygame.font.SysFont(None, 40)
        self.countdown_font = pygame.font.SysFont(None, 80)
        self.level_complete_font = pygame.font.SysFont(None, 160)
        self.game_over_font = pygame.font.SysFont(None, 180)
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

    def render_game(self, session: Session) -> None:
        self.screen.fill("black")
        self.draw_maze()
        self.draw_char(session.world.player)
        self.draw_all_pacgums(session.world.pacgums,
                              session.world.super_pacgums)
        self.draw_ghosts(session.world.ghosts)
        self.draw_hud(session)
        pygame.display.flip()

    def draw_cell(self, cell: Cell, cell_x: int, cell_y: int) -> None:
        """
        Draws a single cell
        """
        line_width = 5
        x_screen, y_screen = self.xy_to_screen(cell_x, cell_y)
        rects = {
            "north": pygame.Rect(x_screen, y_screen,
                                 self.cell_width + line_width, line_width),
            "east": pygame.Rect(x_screen + self.cell_width,
                                y_screen + line_width,
                                line_width, self.cell_height),
            "south": pygame.Rect(x_screen, y_screen + self.cell_height,
                                 self.cell_width + line_width, line_width),
            "west": pygame.Rect(x_screen, y_screen + line_width,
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

    def draw_all_pacgums(self,
                         pacgums: set[tuple[int, int]],
                         super_pacgums: set[tuple[int, int]]) -> None:
        for pacgum in pacgums:
            self.draw_pacgum(pacgum, 4)
        for super_pacgum in super_pacgums:
            self.draw_pacgum(super_pacgum, 8)

    def draw_pacgum(self, pellet_coords: tuple[int, int], size: int) -> None:
        """
        Draws single pacgum
        """
        x_screen, y_screen = self.xy_to_screen(
            pellet_coords[0] + 0.5, pellet_coords[1] + 0.5)
        centre = pygame.Vector2(x_screen, y_screen)
        pygame.draw.circle(self.screen, 'white', centre, size)

    def draw_ghosts(self, ghosts: list[Ghost]) -> None:
        for ghost, colour in zip(ghosts, ["red", "cyan", "orange", "pink"]):
            t = ghost.progress
            x = ghost.prev_cell[0] + (ghost.cell[0] - ghost.prev_cell[0]) * t
            y = ghost.prev_cell[1] + (ghost.cell[1] - ghost.prev_cell[1]) * t

            x_screen, y_screen = self.xy_to_screen(x + 0.5, y + 0.5)
            centre = pygame.Vector2(x_screen, y_screen)
            pygame.draw.circle(self.screen, colour, centre, 14)

            ghost_rect = pygame.Rect(x_screen - 14, y_screen,
                                     28, 14)
            pygame.draw.rect(self.screen, colour, ghost_rect)

            # draw circles at bottom of ghost
            for offset in [3, 10.66, 18.33, 25]:
                centre = pygame.Vector2(x_screen - 14 + offset, y_screen + 14)
                pygame.draw.circle(self.screen, colour, centre, 3)

            # draw eyes
            for offset in [-7, 7]:
                centre = pygame.Vector2(x_screen + offset, y_screen - 2)
                pygame.draw.circle(self.screen, 'white', centre, 5)
            for offset in [-9, 5]:
                centre = pygame.Vector2(x_screen + offset, y_screen - 2)
                pygame.draw.circle(self.screen, 'blue', centre, 3)

    def draw_char(self, player: Player) -> None:
        t = player.progress
        x = player.prev_cell[0] + (player.cell[0] - player.prev_cell[0]) * t
        y = player.prev_cell[1] + (player.cell[1] - player.prev_cell[1]) * t
        # print(x, y)
        x_screen, y_screen = self.xy_to_screen(x + 0.5, y + 0.5)
        # x_screen, y_screen = self.xy_to_screen(cell[0] + 0.5, cell[1] + 0.5)
        centre = pygame.Vector2(x_screen, y_screen)
        pygame.draw.circle(self.screen, 'yellow', centre, 14)

        if player.direction == Direction.NORTH:
            triangle = [[x + 0.5, y + 0.5],
                        [x + 0.35, y + 0.2],
                        [x + 0.65, y + 0.2]]
        elif player.direction == Direction.EAST:
            triangle = [[x + 0.5, y + 0.5],
                        [x + 0.8, y + 0.35],
                        [x + 0.8, y + 0.65]]
        elif player.direction == Direction.SOUTH:
            triangle = [[x + 0.5, y + 0.5],
                        [x + 0.35, y + 0.8],
                        [x + 0.65, y + 0.8]]
        elif player.direction == Direction.WEST:
            triangle = [[x + 0.5, y + 0.5],
                        [x + 0.2, y + 0.35],
                        [x + 0.2, y + 0.65]]
        tc1 = self.xy_to_screen(triangle[0][0], triangle[0][1])
        tc2 = self.xy_to_screen(triangle[1][0], triangle[1][1])
        tc3 = self.xy_to_screen(triangle[2][0], triangle[2][1])
        pygame.draw.polygon(self.screen, "black",
                            [[tc1[0], tc1[1]],
                             [tc2[0], tc2[1]],
                             [tc3[0], tc3[1]]])

    def draw_hud(self, session: Session) -> None:
        self.draw_score(session.world.level_score)
        self.draw_level(session.world.level)
        self.draw_lives(session.lives)

    def draw_score(self, score: int) -> None:
        x_screen, y_screen = self.xy_to_screen(0.5, -0.5)
        score_text = self.hub_font.render("Score: " + str(score),
                                          True, "yellow")
        text_rect = score_text.get_rect(center=(x_screen, y_screen))
        pygame.draw.rect(self.screen, 'black', text_rect)
        self.screen.blit(score_text, text_rect)

    def draw_level(self, level: int) -> None:
        x_screen, y_screen = self.xy_to_screen(self.maze_width - 0.5, -0.5)
        score_text = self.hub_font.render("Level: " + str(level),
                                          True, "yellow")
        text_rect = score_text.get_rect(center=(x_screen, y_screen))
        pygame.draw.rect(self.screen, 'black', text_rect)
        self.screen.blit(score_text, text_rect)

    def draw_lives(self, lives: int) -> None:
        x_screen, y_screen = self.xy_to_screen(0.5, self.maze_height + 0.5)
        score_text = self.hub_font.render("Lives: " + str(lives),
                                          True, "yellow")
        text_rect = score_text.get_rect(center=(x_screen, y_screen))
        pygame.draw.rect(self.screen, 'black', text_rect)
        self.screen.blit(score_text, text_rect)

    def countdown_game(self, session: Session) -> None:
        level = self.world.level

        countdown = [f"LEVEL {level}", "3", "2", "1", "GO"]

        funcs = [self.draw_char,
                 self.draw_ghosts,
                 self.draw_all_pacgums,
                 self.draw_maze,
                 self.draw_hud]

        args_list = [(session.world.player,),
                     (session.world.ghosts,),
                     (session.world.pacgums,
                     session.world.super_pacgums),
                     (),
                     (session,)]

        self.screen.fill("black")

        funcs_c = []
        args_c = []

        for text, func, args in zip(countdown, funcs, args_list):
            self.screen.fill("black")

            funcs_c.append(func)
            args_c.append(args)
            for f, a in zip(funcs_c[::-1], args_c[::-1]):
                f(*a)

            text = self.countdown_font.render(text, True, "yellow")
            text_rect = text.get_rect(
                center=(self.screen_width / 2, self.screen_height / 2))
            pygame.draw.rect(self.screen, 'black', text_rect)
            self.screen.blit(text, text_rect)

            pygame.display.flip()
            time.sleep(1)

    def game_over(self) -> None:
        text = self.game_over_font.render("GAME OVER", True, "yellow")
        text_rect = text.get_rect(
            center=(self.screen_width / 2, self.screen_height / 2))
        pygame.draw.rect(self.screen, 'black', text_rect)
        self.screen.blit(text, text_rect)
        pygame.display.flip()
        time.sleep(2)

    def level_complete(self) -> None:
        self.font = pygame.font.SysFont(None, 180)
        text = self.font.render(f"LEVEL {self.world.level} COMPLETE",
                                True, "yellow")
        text_rect = text.get_rect(
            center=(self.screen_width / 2, self.screen_height / 2))
        pygame.draw.rect(self.screen, 'black', text_rect)
        self.screen.blit(text, text_rect)
        pygame.display.flip()
        time.sleep(2)

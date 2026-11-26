import pygame
from preprocessors import Cell
from .game_utils import (Player, Ghost, World, Session, GhostMode, Direction)
import math
import time
from shared_utils import DisplayOptions, render_text


class GameRenderer:
    """
    Responsible for rendering each game level
    """

    def __init__(self, screen: pygame.Surface,
                 display_options: DisplayOptions) -> None:
        self.screen = screen
        self.display_options = display_options

    def setup_maze(self, world: World) -> None:

        self.font = pygame.font.SysFont(None, 40)
        self.hud_font = pygame.font.SysFont(None, 40)
        self.countdown_font = pygame.font.SysFont(None, 80)
        self.level_complete_font = pygame.font.SysFont(None, 160)
        self.game_over_font = pygame.font.SysFont(None, 180)

        self.world = world
        self.grid = world.grid
        self.maze = world.grid.maze

        disp_opt = self.display_options
        self.maze_width = len(self.maze.cells[0])
        self.maze_height = len(self.maze.cells)
        self.cell_width = round(((disp_opt.screen_width
                                  - 2 * disp_opt.border_size)
                                / self.maze_width))
        self.cell_height = round(((disp_opt.screen_height
                                   - 2 * disp_opt.border_size)
                                 / self.maze_height))

        self.line_width = round(min(self.cell_width / 10,
                                self.cell_height / 10))
        self.char_size = round(min(self.cell_height, self.cell_width) / 2.75)
        self.pacgum_size = self.char_size / 4
        self.super_pacgum_size = self.char_size / 2

    def xy_to_screen(self, x: float, y: float) -> tuple[float, float]:
        """
        Converts graph x, y coordinates to screen x, y coordinates.
        """
        disp_opt = self.display_options
        x_screen = x * (
            (disp_opt.screen_width - 2 * disp_opt.border_size)
            / self.maze_width) + disp_opt.border_size
        y_screen = y * (
            (disp_opt.screen_height - 2 * disp_opt.border_size)
            / self.maze_height) + disp_opt.border_size

        return (x_screen, y_screen)

    def render_game(self, session: Session) -> None:
        self.screen.fill(self.display_options.background_colour)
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
        disp_opt = self.display_options
        line_width = self.line_width
        x_screen, y_screen = self.xy_to_screen(cell_x, cell_y)
        rects = {
            "north": pygame.Rect(x_screen, y_screen,
                                 self.cell_width, line_width),
            "east": pygame.Rect(x_screen + self.cell_width,
                                y_screen,
                                line_width, self.cell_height + line_width),
            "south": pygame.Rect(x_screen, y_screen + self.cell_height,
                                 self.cell_width + line_width, line_width),
            "west": pygame.Rect(x_screen, y_screen,
                                line_width, self.cell_height + line_width)
        }
        if (cell.north and not (cell_y != 0 and
                                self.grid.is_sealed(cell_x, cell_y - 1))):
            pygame.draw.rect(self.screen,
                             disp_opt.draw_colour, rects['north'])
        if (cell.west and not (cell_x != 0 and
                               self.grid.is_sealed(cell_x - 1, cell_y))):
            pygame.draw.rect(self.screen,
                             disp_opt.draw_colour, rects['west'])

        if (cell_x == self.maze_width - 1) and cell.east:
            pygame.draw.rect(self.screen,
                             disp_opt.draw_colour, rects['east'])
        if (cell_y == self.maze_height - 1) and cell.south:
            pygame.draw.rect(self.screen,
                             disp_opt.draw_colour, rects['south'])

    def draw_sealed_cell(self, cell_x: int, cell_y: int) -> None:
        x_screen, y_screen = self.xy_to_screen(cell_x, cell_y)
        rect = (x_screen, y_screen,
                self.cell_width + self.line_width,
                self.cell_height + 0.5 * self.line_width)
        pygame.draw.rect(self.screen,
                         self.display_options.pacgum_colour,
                         rect)

    def draw_maze(self) -> None:
        """
        Draws maze
        """
        for y, row in enumerate(self.maze.cells):
            for x, cell in enumerate(row):
                if not self.grid.is_sealed(x, y):
                    self.draw_cell(cell, x, y)
                else:
                    self.draw_sealed_cell(x, y)

    def draw_all_pacgums(self,
                         pacgums: set[tuple[int, int]],
                         super_pacgums: set[tuple[int, int]]) -> None:
        for pacgum in pacgums:
            self.draw_pacgum(pacgum, self.pacgum_size)
        for super_pacgum in super_pacgums:
            self.draw_pacgum(super_pacgum, self.super_pacgum_size)

    def draw_pacgum(self, pellet_coords: tuple[int, int], size: int) -> None:
        """
        Draws single pacgum
        """
        x_screen, y_screen = self.xy_to_screen(
            pellet_coords[0] + 0.5, pellet_coords[1] + 0.5)
        centre = pygame.Vector2(x_screen, y_screen)
        pygame.draw.circle(self.screen,
                           self.display_options.pacgum_colour, centre, size)

    def draw_ghosts(self, ghosts: list[Ghost]) -> None:
        disp_opt = self.display_options
        for ghost, colour in zip(ghosts, self.display_options.ghost_colours):
            if ghost.mode == GhostMode.EATEN:
                continue
            eye_colour = disp_opt.ghost_eyes
            if ghost.mode == GhostMode.EXPOSED:
                colour = disp_opt.ghost_colour_scared
                eye_colour = disp_opt.ghost_eyes_scared
            t = ghost.progress
            x = ghost.prev_cell[0] + (ghost.cell[0] - ghost.prev_cell[0]) * t
            y = ghost.prev_cell[1] + (ghost.cell[1] - ghost.prev_cell[1]) * t

            x_screen, y_screen = self.xy_to_screen(x + 0.5, y + 0.5)
            centre = pygame.Vector2(x_screen, y_screen)
            pygame.draw.circle(self.screen, colour, centre, self.char_size)

            ghost_rect = pygame.Rect(x_screen - self.char_size, y_screen,
                                     2 * self.char_size, self.char_size)
            pygame.draw.rect(self.screen, colour, ghost_rect)

            # draw circles at bottom of ghost
            circle_radius = round(self.char_size / 5)
            gap = (self.char_size * 2 - 8 * circle_radius) / 3
            for offset in [circle_radius,
                           3 * circle_radius + gap,
                           2 * self.char_size - 3 * circle_radius - gap,
                           self.char_size * 2 - circle_radius]:
                centre = pygame.Vector2(x_screen - self.char_size + offset,
                                        y_screen + self.char_size)
                pygame.draw.circle(self.screen, colour, centre, circle_radius)

            # draw eyes
            x_offset = self.char_size / 2
            y_offset = round(self.char_size / 7)
            white_size = round(self.char_size / 3)
            pupil_size = round(self.char_size / 5)
            diff = white_size - pupil_size
            for offset in [-x_offset, x_offset]:
                centre = pygame.Vector2(x_screen + offset, y_screen - y_offset)
                pygame.draw.circle(self.screen, 'white', centre, white_size)
            for offset in [-x_offset - diff, x_offset - diff]:
                centre = pygame.Vector2(x_screen + offset, y_screen - y_offset)
                pygame.draw.circle(self.screen,
                                   eye_colour,
                                   centre, pupil_size)

    def draw_char(self, player: Player) -> None:
        t = player.progress
        x = player.prev_cell[0] + (player.cell[0] - player.prev_cell[0]) * t
        y = player.prev_cell[1] + (player.cell[1] - player.prev_cell[1]) * t
        char_r = self.char_size

        x_screen, y_screen = self.xy_to_screen(x + 0.5, y + 0.5)
        centre = pygame.Vector2(x_screen, y_screen)
        pygame.draw.circle(self.screen,
                           self.display_options.pacman_colour,
                           centre, char_r)

        # defines pacman mouth opening and closing
        progress = max(x % 1, y % 1)
        progress_factor = math.sin(math.pi * progress)
        angle = (1 - progress_factor) * math.pi / 6

        if player.direction == Direction.NORTH:
            theta_1 = 3 * math.pi / 2 - angle
            theta_2 = 3 * math.pi / 2 + angle
            x_offset = [char_r * math.cos(theta_1), char_r * math.cos(theta_2)]
            y_offset = [-char_r, -char_r]
        elif player.direction == Direction.EAST:
            theta_1 = -angle
            theta_2 = angle
            x_offset = [char_r, char_r]
            y_offset = [char_r * math.sin(theta_1), char_r * math.sin(theta_2)]
        elif player.direction == Direction.SOUTH:
            theta_1 = math.pi / 2 - angle
            theta_2 = math.pi / 2 + angle
            x_offset = [char_r * math.cos(theta_1), char_r * math.cos(theta_2)]
            y_offset = [char_r, char_r]
        elif player.direction == Direction.WEST:
            theta_1 = math.pi - angle
            theta_2 = math.pi + angle
            x_offset = [-char_r, -char_r]
            y_offset = [char_r * math.sin(theta_1), char_r * math.sin(theta_2)]
        tc1 = (x_screen, y_screen)
        tc2 = (x_screen + x_offset[0], y_screen + y_offset[0])
        tc3 = (x_screen + x_offset[1], y_screen + y_offset[1])
        pygame.draw.polygon(self.screen,
                            self.display_options.background_colour,
                            [[tc1[0], tc1[1]],
                             [tc2[0], tc2[1]],
                             [tc3[0], tc3[1]]])

    def draw_hud(self, session: Session) -> None:
        self.draw_score(session.world.level_score)
        self.draw_level(session.world.level)
        self.draw_lives(session.lives)
        self.draw_timeout(session.world.time_left)

    def draw_timeout(self, t_out: float) -> None:
        disp_opt = self.display_options
        render_text("Time left: " + str(int(t_out)),
                    (disp_opt.screen_width - disp_opt.border_size,
                     disp_opt.screen_height - disp_opt.border_size / 2),
                    disp_opt.hud_font, disp_opt.text_colour,
                    self.screen, alignment="midright")

    def draw_score(self, score: int) -> None:
        disp_opt = self.display_options
        render_text("Score: " + str(score),
                    (disp_opt.border_size,
                     disp_opt.border_size / 2),
                    disp_opt.hud_font, disp_opt.text_colour,
                    self.screen, alignment="midleft")

    def draw_level(self, level: int) -> None:
        disp_opt = self.display_options
        render_text("Level: " + str(level),
                    (disp_opt.screen_width - disp_opt.border_size,
                     disp_opt.border_size / 2),
                    disp_opt.hud_font, disp_opt.text_colour,
                    self.screen, alignment="midright")

    def draw_lives(self, lives: int) -> None:
        disp_opt = self.display_options
        render_text("Lives: " + str(lives),
                    (disp_opt.border_size,
                     disp_opt.screen_height - disp_opt.border_size / 2),
                    disp_opt.hud_font, disp_opt.text_colour,
                    self.screen, alignment="midleft")

    def countdown_game(self, session: Session) -> None:
        disp_opt = self.display_options
        level = session.world.level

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

        self.screen.fill(disp_opt.background_colour)

        funcs_c = []
        args_c = []

        for text, func, args in zip(countdown, funcs, args_list):
            self.screen.fill(disp_opt.background_colour)

            funcs_c.append(func)
            args_c.append(args)
            for f, a in zip(funcs_c[::-1], args_c[::-1]):
                f(*a)

            render_text(text,
                        (disp_opt.screen_width / 2,
                         (disp_opt.screen_height / 2 -
                          2 * disp_opt.border_size)),
                        disp_opt.announce_font, disp_opt.text_colour,
                        self.screen, alignment="center",
                        background_colour=disp_opt.background_colour)
            pygame.display.flip()
            time.sleep(1)

    def game_over(self) -> None:
        disp_opt = self.display_options
        render_text("GAME",
                    (disp_opt.screen_width / 2,
                        disp_opt.screen_height / 2 - 2 * disp_opt.border_size),
                    disp_opt.announce_font, disp_opt.text_colour,
                    self.screen, alignment="center",
                    background_colour=disp_opt.background_colour)
        render_text("OVER",
                    (disp_opt.screen_width / 2,
                        disp_opt.screen_height / 2 + 2 * disp_opt.border_size),
                    disp_opt.announce_font, disp_opt.text_colour,
                    self.screen, alignment="center",
                    background_colour=disp_opt.background_colour)
        pygame.display.flip()
        time.sleep(2)

    def level_complete(self) -> None:
        disp_opt = self.display_options
        render_text(f"LEVEL {self.world.level}",
                    (disp_opt.screen_width / 2,
                        disp_opt.screen_height / 2 - 2 * disp_opt.border_size),
                    disp_opt.announce_font, disp_opt.text_colour,
                    self.screen, alignment="center",
                    background_colour=disp_opt.background_colour)
        render_text("COMPLETE",
                    (disp_opt.screen_width / 2,
                        disp_opt.screen_height / 2 + disp_opt.border_size),
                    disp_opt.announce_font, disp_opt.text_colour,
                    self.screen, alignment="center",
                    background_colour=disp_opt.background_colour)
        pygame.display.flip()
        time.sleep(2)

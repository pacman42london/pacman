import pygame
from preprocessors import Cell
from .game_utils import (Player, Ghost, World, Session, GhostMode, Direction)
import math
import time
from shared_utils import DisplayOptions, render_text


class GameRenderer:
    """
    Frontend for the game. Renders each level in real time.

    Provide methods for rendering the game and in-game messages.

    Attributes:
        screen: The main Pygame surface used to display the program.
        display_options: Configuration options for the display.
    """

    def __init__(self, screen: pygame.Surface,
                 display_options: DisplayOptions) -> None:
        """
        Initialise the game renderer.

        Args:
            screen: The main Pygame surface used to display the program.
            display_options: Configuration options for the display.

        Returns:
            None.
        """

        self.screen = screen
        self.display_options = display_options

    def setup_maze(self, world: World) -> None:
        """
        Setup the maze for the level.

        Scales all of the maze, char, pacgum dimensions to fit the screen.

        Args:
            world: World with all world and maze info.

        Returns:
            None
        """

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
        self.ghost_surfaces = self.setup_ghost_surfaces(
            disp_opt.ghost_colours, disp_opt.ghost_eyes)
        self.ghost_surfaces |= self.setup_ghost_surfaces(
            [disp_opt.ghost_colour_scared], disp_opt.ghost_eyes_scared)

    def xy_to_screen(self, x: float, y: float) -> tuple[float, float]:
        """
        Converts graph x, y coordinates to screen x, y coordinates.

        Args:
            x: x coordinate.
            y: y coordinate.

        Returns:
            Corresponding coordinates on screen in pixels.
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
        """
        Render entire game calling other render methods.

        Args:
            session: Session with all current game information.

        Returns:
            None
        """

        self.screen.fill(self.display_options.background_colour)
        self.draw_maze()
        self.draw_char(session.world.player)
        self.draw_all_pacgums(session.world.pacgums,
                              session.world.super_pacgums)
        self.draw_ghosts(session.world.ghosts)
        self.draw_hud(session)
        pygame.display.flip()

    def setup_ghost_surfaces(self, ghost_colours: list[tuple[int, int, int]],
                             eye_colour: tuple[int, int, int]
                             ) -> dict[tuple[int, int, int], pygame.Surface]:
        """
        Setup ghost surfaces at beginning of level, scaled to maze.

        Args:
            ghost_colours: RGB colours of the 4 ghosts.
            eye_colour: RGB eye colour of the 4 ghosts.

        Returns:
            ghost_surfaces: dictionary with RGB ghost colours as key and
                Pygame surfaces as values.
        """

        char_size = self.char_size
        tent_radius = round(char_size / 5)
        ghost_surfaces: dict[tuple[int, int, int], pygame.Surface] = {}
        for colour in ghost_colours:
            # create surface capable of transparency
            ghost_surf = pygame.Surface((2 * char_size,
                                         2 * char_size + tent_radius),
                                        pygame.SRCALPHA)

            # draw body
            pygame.draw.circle(ghost_surf, colour,
                               (char_size, char_size), char_size)
            ghost_rect = pygame.Rect(0, char_size, 2 * char_size, char_size)
            pygame.draw.rect(ghost_surf, colour, ghost_rect)

            # draw skirt
            gap = (char_size * 2 - 8 * tent_radius) / 3
            for offset in [tent_radius,
                           3 * tent_radius + gap,
                           2 * char_size - 3 * tent_radius - gap,
                           char_size * 2 - tent_radius]:
                pygame.draw.circle(ghost_surf, colour,
                                   (offset, 2 * char_size), tent_radius)

            # draw eyes
            x_offset = self.char_size / 2
            y_offset = round(self.char_size / 7)
            white_size = round(self.char_size / 3)
            pupil_size = round(self.char_size / 5)
            diff = white_size - pupil_size
            for offset in [-x_offset, x_offset]:
                pygame.draw.circle(ghost_surf, 'white',
                                   (char_size + offset, char_size - y_offset),
                                   white_size)
            for offset in [-x_offset - diff, x_offset - diff]:
                pygame.draw.circle(ghost_surf, eye_colour,
                                   (char_size + offset, char_size - y_offset),
                                   pupil_size)

            ghost_surfaces[colour] = ghost_surf

        return ghost_surfaces

    def draw_cell(self, cell: Cell, cell_x: int, cell_y: int) -> None:
        """
        Draws a single cell of the maze.

        Args:
            cell: Cell with wall information.
            cell_x: x coordinate of the cell.
            cell_y: y coordinate of the cell.

        Returns:
            None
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
        """
        Draw sealed cells (which form 42 shape).

        Args:
            cell_x: x coordinate of the cell.
            cell_y: y coordinate of the cell.

        Returns:
            None
        """

        x_screen, y_screen = self.xy_to_screen(cell_x, cell_y)
        rect = (x_screen, y_screen,
                self.cell_width + self.line_width,
                self.cell_height + 0.5 * self.line_width)
        pygame.draw.rect(self.screen,
                         self.display_options.pacgum_colour,
                         rect)

    def draw_maze(self) -> None:
        """
        Draw entire maze, looping calling draw_cell and draw_sealed_cell.

        Args:
            None

        Returns:
            None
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
        """
        Draw all pacgums in the maze.

        Args:
            pacgums: set of x, y coordinates representing all pacgum positions.
            super_pacgums: same representing all super pacgum positions.

        Returns:
            None
        """

        for pacgum in pacgums:
            self.draw_pacgum(pacgum, self.pacgum_size)
        for super_pacgum in super_pacgums:
            self.draw_pacgum(super_pacgum, self.super_pacgum_size)

    def draw_pacgum(self, pellet_coords: tuple[int, int], size: int) -> None:
        """
        Draws single pacgum.

        Args:
            pellet_coords: x, y coordinates of the pacgum.
            size: size in pixels to draw pacgum.

        Returns:
            None
        """

        x_screen, y_screen = self.xy_to_screen(
            pellet_coords[0] + 0.5, pellet_coords[1] + 0.5)
        pygame.draw.circle(self.screen,
                           self.display_options.pacgum_colour,
                           (x_screen, y_screen), size)

    def draw_ghosts(self, ghosts: list[Ghost]) -> None:
        """
        Draw all ghosts.

        Args:
            ghosts: List of Ghosts to draw.

        Returns:
            None
        """

        disp_opt = self.display_options
        for ghost, colour in zip(ghosts, self.display_options.ghost_colours):

            t = ghost.progress
            x = ghost.prev_cell[0] + (ghost.cell[0] - ghost.prev_cell[0]) * t
            y = ghost.prev_cell[1] + (ghost.cell[1] - ghost.prev_cell[1]) * t
            x_screen, y_screen = self.xy_to_screen(x + 0.5, y + 0.5)

            ghost_surf = self.ghost_surfaces[colour]
            if ghost.mode == GhostMode.CHASE:
                self.screen.blit(ghost_surf,
                                 ghost_surf.get_rect(
                                     center=(x_screen, y_screen)))
            elif ghost.mode == GhostMode.EXPOSED:
                ghost_surf = self.ghost_surfaces[disp_opt.ghost_colour_scared]
                # ghost flashes in last 3 seconds of exposed
                if ghost.exposed_left < 3:
                    if int(max(ghost.exposed_left, 0) ** 0.5 * 16) % 2 == 0:
                        ghost_surf = self.ghost_surfaces[colour]
                self.screen.blit(ghost_surf,
                                 ghost_surf.get_rect(
                                     center=(x_screen, y_screen)))
            elif ghost.mode == GhostMode.EATEN:
                if ghost.respawn_left > 3:
                    continue
                else:
                    # ghost fades back in over last 3 seconds
                    ghost_surf.set_alpha(255 * (1 - ghost.respawn_left / 3))
                    self.screen.blit(ghost_surf,
                                     ghost_surf.get_rect(
                                         center=(x_screen, y_screen)))

    def draw_char(self, player: Player) -> None:
        """
        Draw player character (pac-man).

        Depending on position, mouth opens and closes.

        Args:
            player: Player current information.

        Returns:
            None
        """

        t = player.progress
        x = player.prev_cell[0] + (player.cell[0] - player.prev_cell[0]) * t
        y = player.prev_cell[1] + (player.cell[1] - player.prev_cell[1]) * t
        char_r = self.char_size

        x_screen, y_screen = self.xy_to_screen(x + 0.5, y + 0.5)
        pygame.draw.circle(self.screen,
                           self.display_options.pacman_colour,
                           (x_screen, y_screen), char_r)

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
        """
        Call other methods to draw all of in-game hud.

        Args:
            session: Session current information.

        Returns:
            None
        """

        self.draw_score(session.world.level_score)
        self.draw_level(session.world.level)
        self.draw_lives(session.lives)
        self.draw_timeout(session.world.time_left)

    def draw_timeout(self, t_out: float) -> None:
        """
        Draw time remaining on current level.

        Args:
            t_out: time remaning on current level.

        Returns:
            None
        """

        disp_opt = self.display_options
        render_text("Time left: " + str(int(t_out)),
                    (disp_opt.screen_width - disp_opt.border_size,
                     disp_opt.screen_height - disp_opt.border_size / 2),
                    disp_opt.hud_font, disp_opt.text_colour,
                    self.screen, alignment="midright")

    def draw_score(self, score: int) -> None:
        """
        Draw current score.

        Args:
            score: Current score.

        Returns:
            None
        """

        disp_opt = self.display_options
        render_text("Score: " + str(score),
                    (disp_opt.border_size,
                     disp_opt.border_size / 2),
                    disp_opt.hud_font, disp_opt.text_colour,
                    self.screen, alignment="midleft")

    def draw_level(self, level: int) -> None:
        """
        Draw current level.

        Args:
            level: Current level.

        Returns:
            None
        """

        disp_opt = self.display_options
        render_text("Level: " + str(level),
                    (disp_opt.screen_width - disp_opt.border_size,
                     disp_opt.border_size / 2),
                    disp_opt.hud_font, disp_opt.text_colour,
                    self.screen, alignment="midright")

    def draw_lives(self, lives: int) -> None:
        """
        Draw current lives remaining.

        Args:
            lives: Current lives remaining.

        Returns:
            None
        """

        disp_opt = self.display_options
        render_text("Lives: " + str(lives),
                    (disp_opt.border_size,
                     disp_opt.screen_height - disp_opt.border_size / 2),
                    disp_opt.hud_font, disp_opt.text_colour,
                    self.screen, alignment="midleft")

    def countdown_game(self, session: Session) -> None:
        """
        Render message counting down to level starting.

        Args:
            session: Session current info.

        Returns:
            None
        """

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
        """
        Render game over message.

        Args:
            None

        Returns:
            None
        """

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
        """
        Render level complete message.

        Args:
            None

        Returns:
            None
        """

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

    def game_complete(self) -> None:
        """
        Render game complete message.

        Args:
            None

        Returns:
            None
        """

        disp_opt = self.display_options
        self.screen.fill(disp_opt.background_colour)
        render_text("GAME",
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
        time.sleep(3)

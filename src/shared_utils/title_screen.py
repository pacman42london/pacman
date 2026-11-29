from .program_state import ProgramState
from .display_options import DisplayOptions
from .render_utils import render_text
import pygame
import math


class TitleScreen:
    """
    Provide methods to run and display the title (startup) screen.

    Attributes:
        screen: The main Pygame surface used to display the program.
        display_options: Configuration options for the display.
    """

    def __init__(self, screen: pygame.Surface,
                 display_options: DisplayOptions) -> None:
        """
        Initialise TitleScreen instance.

        Args:
            screen: The main Pygame surface used to display the program.
            display_options: Configuration options for the display.

        Returns:
            None.
        """

        self.display_options = display_options
        self.screen = screen

    def run_title_screen(self) -> ProgramState:
        """
        Run title screen loop. Handle keyboard inputs and call render.

        ESCAPE to quit, SPACE to continue.

        Args:
            None

        Returns:
            ProgramState which determines program next action/screen.
        """

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return ProgramState.QUIT
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        return ProgramState.MAIN_MENU
                    elif event.key == pygame.K_ESCAPE:
                        return ProgramState.QUIT
            self.render_title_screen()

    def render_title_screen(self) -> None:
        """
        Render the title screen. Displays Pac-Man and prompt to continue.

        Args:
            None

        Returns:
            None
        """

        disp_opt = self.display_options
        x_centre = disp_opt.screen_width / 2
        y_centre = disp_opt.screen_height / 2
        self.screen.fill(disp_opt.background_colour)
        render_text("PA -MAN",
                    (x_centre,
                     y_centre - 0.5 * disp_opt.hs_border_size),
                    disp_opt.title_screen_font, disp_opt.text_colour,
                    self.screen)
        render_text("Press space to start",
                    (x_centre,
                     y_centre + disp_opt.hs_border_size),
                    disp_opt.score_font, disp_opt.text_colour,
                    self.screen)

        pixels = 16
        pacman_surf = pygame.Surface((pixels, pixels), pygame.SRCALPHA)

        char_r = pixels / 2
        x_char = pixels / 2
        y_char = pixels / 2
        pygame.draw.circle(pacman_surf,
                           self.display_options.pacman_colour,
                           (x_char, y_char),
                           char_r)
        x_offset = [char_r, char_r]
        y_offset = [char_r * math.sin(math.pi / 4),
                    char_r * math.sin(-math.pi / 4)]
        tc1 = (x_char, y_char)
        tc2 = (x_char + x_offset[0], y_char + y_offset[0])
        tc3 = (x_char + x_offset[1], y_char + y_offset[1])
        pygame.draw.polygon(pacman_surf,
                            self.display_options.background_colour,
                            [[tc1[0], tc1[1]],
                                [tc2[0], tc2[1]],
                                [tc3[0], tc3[1]]])

        char_r = disp_opt.min_dim // (1440/126)
        x_char = x_centre - 2.1 * char_r
        y_char = y_centre - 0.15 * char_r - 0.5 * disp_opt.hs_border_size
        scaled_up = pygame.transform.scale(pacman_surf,
                                           (2.5 * char_r, 2.1 * char_r))
        self.screen.blit(scaled_up,
                         scaled_up.get_rect(center=(x_char, y_char)))
        pygame.display.flip()

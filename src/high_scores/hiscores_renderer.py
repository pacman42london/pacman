import pygame
from shared_utils import DisplayOptions
from shared_utils import render_text


class HiscoresRenderer:
    """
    Frontend for hiscores.

    Provide methods for rendering the name entry page and
    high scores leaderboard using the configured display options.

    Attributes:
        screen: The main Pygame surface used to display the program.
        display_options: Configuration options for the display.
    """

    def __init__(self, screen: pygame.Surface,
                 display_options: DisplayOptions) -> None:
        """
        Initialise the high scores renderer.

        Args:
            screen: The main Pygame surface used to display the program.
            display_options: Configuration options for the display.

        Returns:
            None.
        """

        self.screen = screen
        self.display_options = display_options
        self.x_centre = display_options.screen_width / 2
        self.y_centre = display_options.screen_height / 2

    def render_entry_page(self, name: str,
                          score: int) -> None:
        """
        Renders the high scores entry page.

        Displays finished game's score and option to enter
        name to save to hiscores.

        Args:
            name: The current player's name.
            score: The current player's score.

        Returns:
            None
        """

        disp_opt = self.display_options
        self.screen.fill(disp_opt.background_colour)

        render_text("SCORE: " + str(score),
                    (1.5 * disp_opt.hs_border_size,
                     self.y_centre - disp_opt.hs_border_size),
                    disp_opt.menu_font, disp_opt.text_colour,
                    self.screen,
                    alignment="midleft")

        render_text("ENTER NAME: " + str(name),
                    (1.5 * disp_opt.hs_border_size,
                     self.y_centre + disp_opt.hs_border_size),
                    disp_opt.menu_font, disp_opt.text_colour,
                    self.screen,
                    alignment="midleft")

        pygame.display.flip()

    def render_leaderboard(self, leaderboard: list[dict[str, str | int]],
                           page: int) -> None:
        """
        Renders the high scores leaderboard.

        Displays 10 entries at a time of the high scores (one page),
        with rank, name and score headers and values.

        Args:
            leaderboard: all of the high scores entries.
            page: the page of the high scores to display (1 page is 10 values).

        Returns:
            None
        """

        disp_opt = self.display_options
        self.screen.fill(disp_opt.background_colour)

        render_text("HIGH SCORES",
                    (self.x_centre,
                     0.5 * disp_opt.hs_border_size),
                    disp_opt.title_font, disp_opt.text_colour,
                    self.screen)

        x_rank = 2 * disp_opt.hs_border_size
        y_subtitle = 1.5 * disp_opt.hs_border_size
        render_text("RANK",
                    (x_rank, y_subtitle),
                    disp_opt.menu_font, disp_opt.text_colour,
                    self.screen)

        x_name = self.x_centre
        render_text("NAME",
                    (x_name, y_subtitle),
                    disp_opt.menu_font, disp_opt.text_colour,
                    self.screen)

        x_score = disp_opt.screen_width - 2 * disp_opt.hs_border_size
        render_text("SCORE",
                    (x_score, y_subtitle),
                    disp_opt.menu_font, disp_opt.text_colour,
                    self.screen)

        start = (page - 1) * 10 + 1
        for i, entry in enumerate(leaderboard[(page - 1) * 10: page * 10]):
            y_entry = (2 * disp_opt.hs_border_size +
                       (i * disp_opt.hs_border_size / 2))

            render_text(str(start + i),
                        (x_rank, y_entry),
                        disp_opt.score_font, disp_opt.text_colour,
                        self.screen)

            render_text(str(entry["name"]),
                        (x_name, y_entry),
                        disp_opt.score_font, disp_opt.text_colour,
                        self.screen)

            render_text(str(entry["score"]),
                        (x_score, y_entry),
                        disp_opt.score_font, disp_opt.text_colour,
                        self.screen)

        pygame.display.flip()

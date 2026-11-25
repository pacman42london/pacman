import pygame
from .hiscores_states import HiscoresReturnState
from shared_utils import DisplayOptions


class HiscoresRenderer:
    """
    Frontend for hiscores.
    Renders entry page, view page and confirm return to main menu.
    """
    def __init__(self, screen: pygame.Surface,
                 display_options: DisplayOptions) -> None:
        self.screen = screen
        self.display_options = display_options
        self.x_centre = display_options.screen_width / 2
        self.y_centre = display_options.screen_height / 2

    def render_text(self, text: str, coords: tuple[int | float, int | float],
                    font: pygame.font.Font, colour: tuple[int, int, int],
                    alignment: str = "center") -> None:
        rendered_text = font.render(text, False, colour)
        rect = rendered_text.get_rect(midleft=(coords[0], coords[1]))
        setattr(rect, alignment, coords)
        self.screen.blit(rendered_text, rect)

    def render_entry_page(self, name: str,
                          score: int) -> None:

        disp_opt = self.display_options
        self.screen.fill(disp_opt.background_colour)

        self.render_text("SCORE: " + str(score),
                         (1.5 * disp_opt.hs_border_size,
                          self.y_centre - disp_opt.hs_border_size),
                         disp_opt.menu_font, disp_opt.text_colour,
                         alignment="midleft")

        self.render_text("ENTER NAME: " + str(name),
                         (1.5 * disp_opt.hs_border_size,
                          self.y_centre + disp_opt.hs_border_size),
                         disp_opt.menu_font, disp_opt.text_colour,
                         alignment="midleft")

        pygame.display.flip()

    def render_leaderboard(self, leaderboard: list[dict[str, str | int]],
                           page: int) -> None:

        disp_opt = self.display_options
        self.screen.fill(disp_opt.background_colour)

        self.render_text("HISCORES",
                         (self.x_centre,
                          0.5 * disp_opt.hs_border_size),
                         disp_opt.title_font, disp_opt.text_colour)

        x_rank = 2 * disp_opt.hs_border_size
        y_subtitle = 1.5 * disp_opt.hs_border_size
        self.render_text("RANK",
                         (x_rank, y_subtitle),
                         disp_opt.menu_font, disp_opt.text_colour)

        x_name = self.x_centre
        self.render_text("NAME",
                         (x_name, y_subtitle),
                         disp_opt.menu_font, disp_opt.text_colour)

        x_score = disp_opt.screen_width - 2 * disp_opt.hs_border_size
        self.render_text("SCORE",
                         (x_score, y_subtitle),
                         disp_opt.menu_font, disp_opt.text_colour)

        start = (page - 1) * 10 + 1
        for i, entry in enumerate(leaderboard[(page - 1) * 10: page * 10]):
            y_entry = (2 * disp_opt.hs_border_size +
                       (i * disp_opt.hs_border_size / 2))

            self.render_text(str(start + i),
                             (x_rank, y_entry),
                             disp_opt.score_font, disp_opt.text_colour)

            self.render_text(str(entry["name"]),
                             (x_name, y_entry),
                             disp_opt.score_font, disp_opt.text_colour)

            self.render_text(str(entry["score"]),
                             (x_score, y_entry),
                             disp_opt.score_font, disp_opt.text_colour)

        pygame.display.flip()

    def render_confirm_return(self, return_state: HiscoresReturnState) -> None:

        disp_opt = self.display_options
        self.screen.fill(disp_opt.background_colour)

        self.render_text("Are you sure you want to",
                         (self.x_centre,
                          self.y_centre - disp_opt.hs_border_size),
                         disp_opt.score_font, disp_opt.text_colour)
        self.render_text("return to the main menu?",
                         (self.x_centre,
                          self.y_centre - 0.5 * disp_opt.hs_border_size),
                         disp_opt.score_font, disp_opt.text_colour)

        if return_state == HiscoresReturnState.YES:
            yes_text_colour = disp_opt.text_colour
            no_text_colour = disp_opt.text_unselected_colour
        elif return_state == HiscoresReturnState.NO:
            no_text_colour = disp_opt.text_colour
            yes_text_colour = disp_opt.text_unselected_colour

        self.render_text("YES",
                         (self.x_centre - 2 * disp_opt.hs_border_size,
                          self.y_centre + 0.5 * disp_opt.hs_border_size),
                         disp_opt.score_font, yes_text_colour)

        self.render_text("NO",
                         (self.x_centre + 2 * disp_opt.hs_border_size,
                          self.y_centre + 0.5 * disp_opt.hs_border_size),
                         disp_opt.score_font, no_text_colour)

        pygame.display.flip()

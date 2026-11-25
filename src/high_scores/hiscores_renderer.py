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

    def render_entry_page(self, name: str,
                          score: int) -> None:

        disp_opt = self.display_options
        self.screen.fill(disp_opt.background_colour)

        x_score = 1.5 * disp_opt.hs_border_size
        y_score = self.y_centre - disp_opt.hs_border_size
        score_text = disp_opt.menu_font.render(
            "SCORE: " + str(score), True,
            disp_opt.text_colour)
        score_rect = score_text.get_rect(midleft=(x_score, y_score))
        self.screen.blit(score_text, score_rect)

        x_name = 1.5 * disp_opt.hs_border_size
        y_name = self.y_centre + disp_opt.hs_border_size
        name_text = disp_opt.menu_font.render(
            "ENTER NAME: " + str(name), True,
            disp_opt.text_colour)
        name_rect = score_text.get_rect(midleft=(x_name, y_name))
        self.screen.blit(name_text, name_rect)

        pygame.display.flip()

    def render_leaderboard(self, leaderboard: list[dict[str, str | int]],
                           page: int) -> None:

        disp_opt = self.display_options

        self.screen.fill(disp_opt.background_colour)

        x_title = self.x_centre
        y_title = 0.5 * disp_opt.hs_border_size
        title_text = disp_opt.title_font.render("HISCORES", True,
                                                disp_opt.text_colour)
        title_rect = title_text.get_rect(center=(x_title, y_title))
        self.screen.blit(title_text, title_rect)

        x_rank = 2 * disp_opt.hs_border_size
        y_subtitle = 1.5 * disp_opt.hs_border_size
        rank_text = disp_opt.menu_font.render("RANK",
                                              False, disp_opt.text_colour)
        rank_rect = rank_text.get_rect(center=(x_rank, y_subtitle))
        self.screen.blit(rank_text, rank_rect)

        x_name = self.x_centre
        name_text = disp_opt.menu_font.render("NAME",
                                              False, disp_opt.text_colour)
        name_rect = name_text.get_rect(center=(x_name, y_subtitle))
        self.screen.blit(name_text, name_rect)

        x_score = disp_opt.screen_width - 2 * disp_opt.hs_border_size
        score_text = disp_opt.menu_font.render("SCORE",
                                               False, disp_opt.text_colour)
        score_rect = score_text.get_rect(center=(x_score, y_subtitle))
        self.screen.blit(score_text, score_rect)

        start = (page - 1) * 10 + 1
        for i, entry in enumerate(leaderboard[(page - 1) * 10: page * 10]):
            y_entry = (2 * disp_opt.hs_border_size +
                       (i * disp_opt.hs_border_size / 2))
            entry_text = disp_opt.score_font.render(str(start + i), False,
                                                    disp_opt.text_colour)
            entry_rect = entry_text.get_rect(center=(x_rank, y_entry))
            self.screen.blit(entry_text, entry_rect)

            entry_text = disp_opt.score_font.render(str(entry["name"]), False,
                                                    disp_opt.text_colour)
            entry_rect = entry_text.get_rect(center=(x_name, y_entry))
            self.screen.blit(entry_text, entry_rect)

            entry_text = disp_opt.score_font.render(str(entry["score"]), False,
                                                    disp_opt.text_colour)
            entry_rect = entry_text.get_rect(center=(x_score, y_entry))
            self.screen.blit(entry_text, entry_rect)

        pygame.display.flip()

    def render_confirm_return(self, return_state: HiscoresReturnState) -> None:

        disp_opt = self.display_options

        self.screen.fill(disp_opt.background_colour)

        x_q = self.x_centre
        y_q = self.y_centre - disp_opt.hs_border_size
        q_text = self.display_options.score_font.render(
            "Are you sure you want to",
            False, disp_opt.text_colour)
        q_rect = q_text.get_rect(center=(x_q, y_q))
        pygame.draw.rect(self.screen, disp_opt.background_colour, q_rect)
        self.screen.blit(q_text, q_rect)

        x_q = self.x_centre
        y_q = self.y_centre - 0.5 * disp_opt.hs_border_size
        q_text = self.display_options.score_font.render(
            "return to the main menu?",
            False, disp_opt.text_colour)
        q_rect = q_text.get_rect(center=(x_q, y_q))
        self.screen.blit(q_text, q_rect)

        if return_state == HiscoresReturnState.YES:
            yes_text_colour = disp_opt.background_colour
            yes_back_colour = disp_opt.text_colour
            no_text_colour = disp_opt.text_colour
            no_back_colour = disp_opt.background_colour
        elif return_state == HiscoresReturnState.NO:
            no_text_colour = disp_opt.background_colour
            no_back_colour = disp_opt.text_colour
            yes_text_colour = disp_opt.text_colour
            yes_back_colour = disp_opt.background_colour

        x_yes = self.x_centre - 2 * disp_opt.hs_border_size
        y_yes = self.y_centre + 0.5 * disp_opt.hs_border_size
        yes_text = self.display_options.score_font.render(
            "YES", False, yes_text_colour)
        yes_rect = yes_text.get_rect(center=(x_yes, y_yes))
        pygame.draw.rect(self.screen, yes_back_colour, yes_rect)
        self.screen.blit(yes_text, yes_rect)

        x_no = self.x_centre + 2 * disp_opt.hs_border_size
        y_no = self.y_centre + 0.5 * disp_opt.hs_border_size
        no_text = self.display_options.score_font.render(
            "NO", False, no_text_colour)
        no_rect = no_text.get_rect(center=(x_no, y_no))
        pygame.draw.rect(self.screen, no_back_colour, no_rect)
        self.screen.blit(no_text, no_rect)

        pygame.display.flip()

import pygame
from .hiscores_states import HiscoresReturnState


class HiscoresRenderer:
    """
    Frontend for hiscores.
    Renders entry page, view page and confirm return to main menu.
    """
    def __init__(self, screen: pygame.Surface,
                 screen_dimensions: tuple[int, int],
                 dark_mode: bool = True) -> None:
        self.screen = screen
        self.screen_width = screen_dimensions[0]
        self.screen_height = screen_dimensions[1]
        self.x_centre = self.screen_width / 2
        self.y_centre = self.screen_height / 2
        self.dark_mode = dark_mode
        self.entry_font = pygame.font.SysFont(None, 100)
        self.title_font = pygame.font.SysFont(None, 80)
        self.subtitle_font = pygame.font.SysFont(None, 60)
        self.score_font = pygame.font.SysFont(None, 40)
        self.border_size = 100
        self.background_colour = "black"
        self.text_colour = "yellow"

    def render_entry_page(self, name: str,
                          score: int) -> None:

        self.screen.fill(self.background_colour)

        x_score = self.x_centre - 2 * self.border_size
        y_score = self.y_centre - self.border_size
        score_text = self.entry_font.render("SCORE: " + str(score), True,
                                            self.text_colour)
        score_rect = score_text.get_rect(center=(x_score, y_score))
        pygame.draw.rect(self.screen, self.background_colour, score_rect)
        self.screen.blit(score_text, score_rect)

        x_name = self.x_centre - 2 * self.border_size
        y_name = self.y_centre + self.border_size
        name_text = self.entry_font.render("ENTER NAME: " + str(name), True,
                                           self.text_colour)
        name_rect = score_text.get_rect(center=(x_name, y_name))
        pygame.draw.rect(self.screen, self.background_colour, name_rect)
        self.screen.blit(name_text, name_rect)

        pygame.display.flip()

    def render_leaderboard(self, leaderboard: list[dict[str, str | int]],
                           page: int) -> None:

        self.screen.fill(self.background_colour)

        x_title = self.x_centre
        y_title = 0.5 * self.border_size
        title_text = self.title_font.render("HISCORES", True,
                                            self.text_colour)
        title_rect = title_text.get_rect(center=(x_title, y_title))
        pygame.draw.rect(self.screen, self.background_colour, title_rect)
        self.screen.blit(title_text, title_rect)

        x_subtitle = self.x_centre
        y_subtitle = 1.5 * self.border_size
        subtitle_text = self.subtitle_font.render("RANK   NAME   SCORE",
                                                  True, self.text_colour)
        subtitle_rect = subtitle_text.get_rect(center=(x_subtitle, y_subtitle))
        pygame.draw.rect(self.screen, self.background_colour, subtitle_rect)
        self.screen.blit(subtitle_text, subtitle_rect)

        start = (page - 1) * 10 + 1
        for i, entry in enumerate(leaderboard[(page - 1) * 10: page * 10]):
            x_score = self.x_centre
            y_score = 2 * self.border_size + (i * self.border_size / 2)
            score_text = self.score_font.render(str(start + i + 1) +
                                                10 * " " +
                                                str(entry["name"]) + 10 * " " +
                                                str(entry["score"]), True,
                                                self.text_colour)
            score_rect = score_text.get_rect(center=(x_score, y_score))
            pygame.draw.rect(self.screen, self.background_colour, score_rect)
            self.screen.blit(score_text, score_rect)

        pygame.display.flip()

    def render_confirm_return(self, return_state: HiscoresReturnState) -> None:
        self.screen.fill(self.background_colour)

        x_q = self.x_centre
        y_q = self.y_centre - self.border_size
        q_text = self.subtitle_font.render(
            "Are you sure you want to return to the main menu?",
            True, self.text_colour)
        q_rect = q_text.get_rect(center=(x_q, y_q))
        pygame.draw.rect(self.screen, self.background_colour, q_rect)
        self.screen.blit(q_text, q_rect)

        if return_state == HiscoresReturnState.YES:
            yes_text_colour = self.background_colour
            yes_back_colour = self.text_colour
            no_text_colour = self.text_colour
            no_back_colour = self.background_colour
        elif return_state == HiscoresReturnState.NO:
            no_text_colour = self.background_colour
            no_back_colour = self.text_colour
            yes_text_colour = self.text_colour
            yes_back_colour = self.background_colour

        x_yes = self.x_centre - 2 * self.border_size
        y_yes = self.y_centre + self.border_size
        yes_text = self.subtitle_font.render(
            "YES",
            True, yes_text_colour)
        yes_rect = yes_text.get_rect(center=(x_yes, y_yes))
        pygame.draw.rect(self.screen, yes_back_colour, yes_rect)
        self.screen.blit(yes_text, yes_rect)

        x_no = self.x_centre + 2 * self.border_size
        y_no = self.y_centre + self.border_size
        no_text = self.subtitle_font.render(
            "NO",
            True, no_text_colour)
        no_rect = no_text.get_rect(center=(x_no, y_no))
        pygame.draw.rect(self.screen, no_back_colour, no_rect)
        self.screen.blit(no_text, no_rect)

        pygame.display.flip()

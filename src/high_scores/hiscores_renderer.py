import pygame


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

    def render_leaderboard(self, leaderboard: list[str]) -> None:
        print(leaderboard)

    def render_confirm_return(self, position: int) -> None:
        print(position)

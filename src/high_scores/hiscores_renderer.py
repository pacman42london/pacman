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
        self.dark_mode = dark_mode
        self.entry_font = pygame.font.SysFont(None, 60)
        self.entry_font = pygame.font.SysFont(None, 60)

    def render_entry_page(self, name: str, char_position: int,
                          score: int) -> None:
        print(name, char_position, score)

    def render_leaderboard(self, leaderboard: list[str]) -> None:
        print(leaderboard)

    def render_confirm_return(self, position: int) -> None:
        print(position)

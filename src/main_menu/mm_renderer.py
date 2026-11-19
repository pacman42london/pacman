import pygame
from .mm_state import Menu

WHITE = (255, 255, 255)
DARK = (100, 100, 100)

LABELS = {"resume": "Resume", "back_to_menu": "Back to menu", "quit_game": "Quit"}


class MenuRenderer():
    """
    Responsible for rendering main menu, pause menu etc
    """
    def __init__(self, screen: pygame.Surface,
                 screen_dimensions: tuple[int, int]) -> None:
        self.screen_w = screen_dimensions[0]
        self.screen_h = screen_dimensions[1]
        self.screen = screen
        self.font = pygame.font.SysFont("courier", 40)

    def render(self, menu: Menu) -> None:
        self.screen.fill(pygame.Color("black"))
        for idx, field in enumerate(menu.fields):
            colour = WHITE if idx == menu.selected else DARK
            text = self.font.render(LABELS[field], True, colour)
            self.screen.blit(text, (335, 305 + idx * 80))
        pygame.display.flip()


"""
if __name__ == "__main__":
    MenuRenderer().render_menu()
"""

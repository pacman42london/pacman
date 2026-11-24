import pygame
from .menu_state import Menu
from shared_utils import DisplayOptions

WHITE = (255, 255, 255)
DARK = (100, 100, 100)


class MenuRenderer():
    """
    Responsible for rendering main menu, pause menu etc
    """
    def __init__(self, screen: pygame.Surface,
                 display_options: DisplayOptions) -> None:
        self.screen = screen
        self.display_options = display_options
        self.font = pygame.font.SysFont("courier", 40)

    def render(self, menu: Menu) -> None:
        self.screen.fill(pygame.Color(self.display_options.background_colour))
        for idx, field in enumerate(menu.fields):
            colour = WHITE if idx == menu.selected else DARK
            text = self.font.render(field.value, True, colour)
            self.screen.blit(text, (335, 305 + idx * 80))
        pygame.display.flip()


"""
if __name__ == "__main__":
    MenuRenderer().render_menu()
"""

import pygame
from .menu_state import Menu
from shared_utils import DisplayOptions


class MenuRenderer():
    """
    Responsible for rendering main menu, pause menu etc
    """
    def __init__(self, screen: pygame.Surface,
                 display_options: DisplayOptions) -> None:
        self.screen = screen
        self.display_options = display_options
        self.font = display_options.menu_font

    def render(self, menu: Menu) -> None:
        self.screen.fill(pygame.Color(self.display_options.background_colour))
        for idx, field in enumerate(menu.fields):
            colour = (self.display_options.text_colour if idx == menu.selected
                      else self.display_options.text_unselected_colour)
            text = self.font.render(field.value, True, colour)
            self.screen.blit(text, (335, 305 + idx * 80))
        pygame.display.flip()


"""
if __name__ == "__main__":
    MenuRenderer().render_menu()
"""

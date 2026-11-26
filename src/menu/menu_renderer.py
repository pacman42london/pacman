import pygame
from .menu_state import Menu
from shared_utils import DisplayOptions, render_text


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
        disp_opt = self.display_options
        self.screen.fill(pygame.Color(disp_opt.background_colour))
        for idx, field in enumerate(menu.fields):
            colour = (self.display_options.text_colour if idx == menu.selected
                      else self.display_options.text_unselected_colour)
            render_text(field.value,
                        (3 * disp_opt.border_size,
                         (disp_opt.screen_height / 2 +
                          2 * (idx - 1) * disp_opt.border_size)),
                        disp_opt.menu_font, colour,
                        self.screen, alignment="midleft")
        pygame.display.flip()


"""
if __name__ == "__main__":
    MenuRenderer().render_menu()
"""

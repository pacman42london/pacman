import pygame
from .menu_state import Menu
from shared_utils import DisplayOptions, render_text


class MenuRenderer():
    """
    Responsible for rendering main menu, pause menu etc
    """
    def __init__(self, screen: pygame.Surface,
                 display_options: DisplayOptions) -> None:
        """Stores the surface and display settings used for drawing.

        ARGS:
            - screen: Surface the menu is drawn on.
            - display_options: Colours, fonts and sizes to draw with."""
        self.screen = screen
        self.display_options = display_options
        self.font = display_options.menu_font

    def render(self, menu: Menu) -> None:
        """Draw a menu and update the display.

        Clears the screen, draws the title near the top.
        The selected field is drawn in the main text colour
        and the others in the unselected colour.

        ARGS:
            - menu: menu to draw.
        """
        disp_opt = self.display_options
        self.screen.fill(pygame.Color(disp_opt.background_colour))
        render_text(menu.title,
                    (disp_opt.screen_width / 2,
                     disp_opt.border_size * 2),
                    disp_opt.title_font, disp_opt.text_colour,
                    self.screen)
        for idx, field in enumerate(menu.fields):
            colour = (self.display_options.text_colour if idx == menu.selected
                      else self.display_options.text_unselected_colour)
            render_text(field.value,
                        (disp_opt.screen_width / 2,
                         (disp_opt.screen_height / 2 +
                          2 * (idx - 1) * disp_opt.border_size)),
                        disp_opt.menu_font, colour,
                        self.screen, alignment="center")
        pygame.display.flip()

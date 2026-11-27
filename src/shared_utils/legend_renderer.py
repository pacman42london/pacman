import pygame
from menu import Menu
from .display_options import DisplayOptions
from .render_utils import render_text


class LegendRenderer():
    """
    Responsible for rendering Legend
    """
    def __init__(self, screen: pygame.Surface,
                 display_options: DisplayOptions) -> None:
        self.screen = screen
        self.display_options = display_options
        self.font = display_options.menu_font

    def render(self, title) -> None:
        disp_opt = self.display_options
        self.screen.fill(pygame.Color(disp_opt.background_colour))
        render_text(title,
                    (disp_opt.screen_width / 2,
                     disp_opt.border_size * 2),
                    disp_opt.title_font, disp_opt.text_colour,
                    self.screen)
        pygame.display.flip()

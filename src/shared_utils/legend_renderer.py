import pygame
from .display_options import DisplayOptions
from .render_utils import render_text

LEGEND: list[tuple[str, str]] = [
        ("Arrows / a w z s", "Move"),
        ("h", "Help"),
        ("tab", "Skip animations"),
        ("space", "Pause game"),
        ("esc", "Mid-game menu"),
        ]


class LegendRenderer():
    """Responsible for rendering Legend"""
    def __init__(self, screen: pygame.Surface,
                 display_options: DisplayOptions) -> None:
        self.screen = screen
        self.display_options = display_options
        self.font = display_options.menu_font

    def render(self, title: str) -> None:
        """Draw the whole legend screen and update the display.

        Fills the background, draws the title centered at the top,
        draws the shortcut rows below it and flips the display."""

        disp_opt = self.display_options
        self.screen.fill(pygame.Color(disp_opt.background_colour))
        render_text(title,
                    (disp_opt.screen_width / 2,
                     disp_opt.border_size * 2),
                    disp_opt.title_font, disp_opt.text_colour,
                    self.screen)
        self._render_legend()
        pygame.display.flip()

    def _render_legend(self) -> None:
        """
        Draw the shortcut rows below the title.

        Each entry of LEGEND takes one row: the key is drawn at tge left
        margin and its description in a second column that starts
        after the widest key so the two columns are aligned.

        The text is scaled down so that the widest row fits
        between the left and right margin.
        """
        disp_opt = self.display_options
        colour = pygame.Color(disp_opt.text_colour)
        margin = disp_opt.border_size * 2
        keys = [self.font.render(key, True, colour)
                for key, _ in LEGEND]
        descs = [self.font.render(desc, True, colour)
                 for _, desc in LEGEND]
        gap = self.font.size("   ")[0]
        key_col = max(s.get_width() for s in keys) + gap
        row_width = key_col + max(s.get_width() for s in descs)
        font_height = self.font.get_height()
        scale = min(
                1.0,
                disp_opt.title_font.get_height() * 0.5 / font_height,
                (disp_opt.screen_width - 2 * margin) / row_width,)
        y = (disp_opt.border_size * 2
             + disp_opt.title_font.get_linesize() * 1.5)
        for key, desc in zip(keys, descs):
            self.screen.blit(self._scaled(key, scale), (margin, y))
            self.screen.blit(self._scaled(desc, scale),
                             (margin + key_col * scale, y))
            y += font_height * scale * 1.5

    @staticmethod
    def _scaled(surface: pygame.Surface, scale: float) -> pygame.Surface:
        """Return the surface resized by the given value"""
        if scale == 1.0:
            return surface
        size = (max(1, int(surface.get_width() * scale)),
                max(1, int(surface.get_height() * scale)))
        return pygame.transform.smoothscale(surface, size)

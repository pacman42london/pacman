from .program_state import ProgramState
from .display_options import DisplayOptions
from .render_utils import render_text
import pygame


class TitleScreen:
    def __init__(self, screen: pygame.Surface,
                 display_options: DisplayOptions) -> None:
        self.display_options = display_options
        self.screen = screen

    def run_title_page(self) -> ProgramState:
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return ProgramState.QUIT
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        return ProgramState.MAIN_MENU
                    elif event.key == pygame.K_ESCAPE:
                        return ProgramState.QUIT
            self.render_title_page()

    def render_title_page(self) -> None:
        disp_opt = self.display_options
        self.screen.fill(disp_opt.background_colour)
        render_text("PAC-MAN",
                    (disp_opt.screen_width / 2,
                     disp_opt.screen_height / 2 - disp_opt.border_size),
                    disp_opt.title_screen_font, disp_opt.text_colour,
                    self.screen)
        render_text("Press space to start",
                    (disp_opt.screen_width / 2,
                     disp_opt.screen_height / 2 + 2 * disp_opt.border_size),
                    disp_opt.score_font, disp_opt.text_colour,
                    self.screen)
        pygame.display.flip()

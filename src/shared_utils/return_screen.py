from shared_utils import render_text, DisplayOptions
import pygame
from enum import Enum


class ReturnState(Enum):
    YES = "yes"
    NO = "no"


class ReturnScreen:
    def __init__(self, screen: pygame.Surface,
                 display_options: DisplayOptions) -> None:
        self.display_options = display_options
        self.screen = screen
        self.return_state = ReturnState.YES
        self.x_centre = display_options.screen_width / 2
        self.y_centre = display_options.screen_height / 2

    def confirm_return(self, prompt: str) -> bool:
        answer = None
        while answer is None:
            self.render_confirm_return(prompt)
            answer = self.handle_keystroke_return(
                                pygame.event.get())
        return answer

    def handle_keystroke_return(self,
                                events: list[pygame.event.Event]
                                ) -> None | bool:
        if events and events[0].type == pygame.KEYDOWN:
            event = events[0]
            if event.key == pygame.K_RETURN:
                if self.return_state == ReturnState.YES:
                    return True
                elif self.return_state == ReturnState.NO:
                    self.return_state = ReturnState.YES
                    return False
            elif (event.key == pygame.K_LEFT and
                    self.return_state == ReturnState.NO):
                self.return_state = ReturnState.YES
            elif (event.key == pygame.K_RIGHT and
                    self.return_state == ReturnState.YES):
                self.return_state = ReturnState.NO

        return None

    def render_confirm_return(self, text: str) -> None:

        disp_opt = self.display_options
        self.screen.fill(disp_opt.background_colour)

        render_text("Are you sure you want to",
                    (self.x_centre,
                     self.y_centre - disp_opt.hs_border_size),
                    disp_opt.score_font, disp_opt.text_colour,
                    self.screen)
        render_text(text,
                    (self.x_centre,
                     self.y_centre - 0.5 * disp_opt.hs_border_size),
                    disp_opt.score_font, disp_opt.text_colour,
                    self.screen)

        if self.return_state == ReturnState.YES:
            yes_text_colour = disp_opt.text_colour
            no_text_colour = disp_opt.text_unselected_colour
        elif self.return_state == ReturnState.NO:
            no_text_colour = disp_opt.text_colour
            yes_text_colour = disp_opt.text_unselected_colour

        render_text("YES",
                    (self.x_centre - 2 * disp_opt.hs_border_size,
                     self.y_centre + 0.5 * disp_opt.hs_border_size),
                    disp_opt.score_font, yes_text_colour,
                    self.screen)

        render_text("NO",
                    (self.x_centre + 2 * disp_opt.hs_border_size,
                     self.y_centre + 0.5 * disp_opt.hs_border_size),
                    disp_opt.score_font, no_text_colour,
                    self.screen)

        pygame.display.flip()

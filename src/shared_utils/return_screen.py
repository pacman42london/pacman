from shared_utils import render_text, DisplayOptions
import pygame
from enum import Enum


class ReturnState(Enum):
    """
    Return state can be yes or no.
    """
    YES = "yes"
    NO = "no"


class ReturnScreen:
    """
    Provide methods for managing and rendering return screen.

    This is a screen with customisable text asking if you are sure that you
    want to "text".

    Attributes:
        screen: The main Pygame surface used to display the program.
        display_options: Configuration options for the display.
        return_state: ReturnState of controller, intialised as YES.
    """

    def __init__(self, screen: pygame.Surface,
                 display_options: DisplayOptions) -> None:
        """
        Initialise ReturnScreen instance with attributes.

        Args:
            screen: The main Pygame surface used to display the program.
            display_options: Configuration options for the display.

        Returns:
            None
        """

        self.display_options = display_options
        self.screen = screen
        self.return_state = ReturnState.YES
        self.x_centre = display_options.screen_width / 2
        self.y_centre = display_options.screen_height / 2

    def confirm_return(self, prompt: str) -> bool:
        """
        Loops return screen render and handle keystroke until True or False.

        Args:
            prompt: Action to be confirmed. e.g. "return to main menu".

        Returns:
            answer: bool confirming yes or no to prompt/action.
        """

        answer = None
        while answer is None:
            self.render_confirm_return(prompt)
            answer = self.handle_keystroke_return(
                                pygame.event.get())
        return answer

    def handle_keystroke_return(self,
                                events: list[pygame.event.Event]
                                ) -> None | bool:
        """
        Handles keyboard input for return screen.

        Left and right to select option. Enter to confirm.

        Args:
            events: List of pygame events, including keyboard events.

        Returns:
            ReturnState if option confirmed or None if not.
        """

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

    def render_confirm_return(self, prompt: str) -> None:
        """
        Render the confirm screen message with prompt argument.

        Args:
            prompt: Action to be confirmed. e.g. "return to main menu".

        Returns:
            None
        """

        disp_opt = self.display_options
        self.screen.fill(disp_opt.background_colour)

        render_text("Are you sure you want to",
                    (self.x_centre,
                     self.y_centre - disp_opt.hs_border_size),
                    disp_opt.score_font, disp_opt.text_colour,
                    self.screen)
        render_text(prompt,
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

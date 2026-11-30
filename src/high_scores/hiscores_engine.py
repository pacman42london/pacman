from .hiscores_states import HiscoresState
import pygame
import json
from preprocessors import HiscoresParser
from math import ceil
from shared_utils import save_path


class HiscoresEngine:
    """
    Backend of hiscores.

    Provide methods to manage scores, handle keyboard inputs in high scores
    and output high scores json file. Also can call high scores json parser.

    Attributes:
        state: Current HiscoresState, initialises to entry page.
        prev_state: Previous HiscoresState, initialises = state.
        hiscores_file: Filepath to the high scores json file location.
        hiscores: Parsed high scores stores in a dictionary with rank,
        name and score info.
        pages: The number of 10 entry pages in hiscores.
        currrent_page: Current page of hiscores, initialised to 1.
        current_name: Name of current player, intialised empty.
    """

    def __init__(self, hiscores_file: str) -> None:
        """
        Initialise HiscoresEngine instance with states, and call parser.
        Store resulting high scores.

        Args:
            hiscores_file: Filepath to the high scores json file location.

        Returns:
            None
        """

        self.state = HiscoresState.ENTER_SCORE
        self.prev_state = HiscoresState.ENTER_SCORE
        self.hiscores_file = hiscores_file
        self.hiscores: list[dict[str, str | int]] = (
            HiscoresParser().parse_hiscores_file(hiscores_file))
        self.pages = ceil(len(self.hiscores) / 10)
        self.curent_page = 1
        self.current_name = ""

    def enter_new_score(self, score: int) -> None:
        """
        Enter new score.

        Args:
            score: Score of the player's current game.

        Returns:
            None
        """

        self.score = score

    def save_score(self, name: str, score: int) -> None:
        """
        Write hiscores to hiscores_file in json format with current score.

        Args:
            name: The current player's name.
            score: Score of the player's current game.

        Returns:
            None
        """

        self.hiscores.append({
            "name": name,
            "score": score})

        with open(save_path(self.hiscores_file), "w") as f:
            json.dump(self.hiscores, f, indent=4)

    def sort_scores(self) -> None:
        """
        Sort stored hiscores into descending order.

        Args:
            None

        Returns:
            None
        """

        sorted_scores = sorted(self.hiscores,
                               key=lambda entry: entry['score'],
                               reverse=True)
        self.hiscores = list(sorted_scores)

    def handle_keystroke_enter(self, events: list[pygame.event.Event]
                               ) -> HiscoresState:
        """
        Handle keyboard inputs in entering name for current score.

        ESCAPE to go to return to main menu confirm screen, RETURN to save,
        accepts alphanumeric chars for name.

        Args:
            events: Keyboard inputs from pygame.event.get().

        Returns:
            HiscoresState which determines which screen to go to next.
        """

        if events and events[0].type == pygame.KEYDOWN:
            event = events[0]
            if event.key == pygame.K_RETURN and len(self.current_name) > 0:
                self.save_score(self.current_name, self.score)
                return HiscoresState.VIEW_HISCORES
            elif event.key == pygame.K_ESCAPE:
                self.prev_state = HiscoresState.ENTER_SCORE
                return HiscoresState.CONFIRM_RETURN
            elif event.key == pygame.K_BACKSPACE:
                if len(self.current_name) > 0:
                    self.current_name = self.current_name[:-1]
            else:
                char = events[0].unicode
                if char.isalnum() and len(self.current_name) < 5:
                    self.current_name += char

        return HiscoresState.ENTER_SCORE

    def handle_keystroke_view(self, events: list[pygame.event.Event]
                              ) -> HiscoresState:
        """
        Handle keyboard inputs in viewing high scores leaderboard.

        ESCAPE to go to return to main menu confirm screen,
        up or down to move a page up or down.

        Args:
            events: Keyboard inputs from pygame.event.get().

        Returns:
            HiscoresState which determines which screen to go to next.
        """
        if events and events[0].type == pygame.KEYDOWN:
            event = events[0]
            if event.key == pygame.K_ESCAPE:
                self.prev_state = HiscoresState.VIEW_HISCORES
                return HiscoresState.CONFIRM_RETURN
            elif event.key == pygame.K_DOWN:
                if self.curent_page < self.pages:
                    self.curent_page += 1
            elif event.key == pygame.K_UP:
                if self.curent_page > 1:
                    self.curent_page -= 1

        return HiscoresState.VIEW_HISCORES

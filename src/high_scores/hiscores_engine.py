from .hiscores_states import HiscoresState
import pygame
import json
from math import ceil


class HiscoresEngine:
    """
    Backend of hiscores.
    Methods to enter new scores, view scores, handle kb inputs,
    output and parse hiscores json file.
    """
    def __init__(self, hiscores_file: str) -> None:
        self.state = HiscoresState.ENTER_SCORE
        self.file = hiscores_file
        self.hiscores: list[dict[str, str | int]] = []
        self.curent_page = 1

    def enter_new_score(self, score: int) -> None:
        self.current_name = ""
        self.score = score

    def parse_hiscores_file(self) -> None:
        """
        Parse, show error page if invalid json/format, no file
        OK to be empty []
        """
        self.hiscores = [{"name": "aaa", "score": 100}]
        self.pages = ceil(len(self.hiscores) / 10)

    def save_score(self) -> None:
        """
        Write self.hiscores to self.file in json
        """
        self.hiscores.append({
            "name": self.current_name,
            "score": self.score})

        with open(self.file, "w") as f:
            json.dump(self.hiscores, f)

    def handle_keystroke_enter(self, events: list[pygame.event.Event]
                               ) -> HiscoresState:
        if events and events[0].type == pygame.KEYDOWN:
            event = events[0]
            if event.key == pygame.K_RETURN:
                self.save_score()
                return HiscoresState.VIEW_HISCORES
            elif event.key == pygame.K_ESCAPE:
                return HiscoresState.CONFIRM_RETURN
            else:
                char = events[0].unicode
                if char.isalnum():
                    self.current_name += char
        return HiscoresState.ENTER_SCORE

    def handle_keystroke_view(self, events: list[pygame.event.Event]
                              ) -> HiscoresState:
        if events and events[0].type == pygame.KEYDOWN:
            event = events[0]
            if event.key == pygame.K_ESCAPE:
                return HiscoresState.CONFIRM_RETURN
            elif event.key == pygame.K_DOWN:
                if self.curent_page < self.pages:
                    self.curent_page += 1
            elif event.key == pygame.K_UP:
                if self.curent_page > 1:
                    self.curent_page -= 1
        return HiscoresState.VIEW_HISCORES

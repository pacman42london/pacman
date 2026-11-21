from .hiscores_states import HiscoresState, HiscoresReturnState
import pygame
import json
from math import ceil
from pydantic import BaseModel, ValidationError, Field, ConfigDict


class HiscoreEntry(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str = Field(min_length=1, max_length=5)
    score: int = Field(ge=0)


class HiscoresEngine:
    """
    Backend of hiscores.
    Methods to enter new scores, view scores, handle kb inputs,
    output and parse hiscores json file.
    """
    def __init__(self, hiscores_file: str) -> None:
        self.state = HiscoresState.ENTER_SCORE
        self.return_state = HiscoresReturnState.YES
        self.prev_state = HiscoresState.ENTER_SCORE
        self.file = hiscores_file
        self.hiscores: list[dict[str, str | int]] = []
        self.curent_page = 1
        self.current_name = ""

    def enter_new_score(self, score: int) -> None:
        # self.current_name = ""
        self.score = score

    def parse_hiscores_file(self) -> None:
        """
        Parse, show error page if invalid json/format, no file
        OK to be empty []
        """
        try:
            print(self.file)
            with open(self.file, "r") as f:
                lines = f.read().split("\n")
            no_comm = "\n".join(
                    line for line in lines
                    if not line.lstrip().startswith("#"))

            hiscores_list = json.loads(no_comm)
            self.hiscores = [HiscoreEntry.model_validate(entry).model_dump()
                             for entry in hiscores_list]

        except FileNotFoundError:
            print(f"{self.file} not found. Proceeding with empty high scores.")

        except json.JSONDecodeError:
            print("JSON file is incorrectly formatted."
                  " Proceeding with empty high scores.")

        except ValidationError as e:
            print("JSON high scores has incorrect keys or values.\n",
                  e,
                  "\nProceeding with empty high scores")

        self.pages = ceil(len(self.hiscores) / 10)

    def save_score(self, name: str, score: int) -> None:
        """
        Write self.hiscores to self.file in json
        """
        self.hiscores.append({
            "name": name,
            "score": score})

        with open(self.file, "w") as f:
            json.dump(self.hiscores, f, indent=4)

    def sort_scores(self) -> list[dict[str, str | int]]:
        sorted_scores = sorted(self.hiscores,
                               key=lambda entry: entry['score'],
                               reverse=True)
        self.hiscores = list(sorted_scores)
        return self.hiscores

    def handle_keystroke_enter(self, events: list[pygame.event.Event]
                               ) -> HiscoresState:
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

    def handle_keystroke_return_to_mm(self,
                                      events: list[pygame.event.Event]
                                      ) -> HiscoresState:
        if events and events[0].type == pygame.KEYDOWN:
            event = events[0]
            if event.key == pygame.K_RETURN:
                if self.return_state == HiscoresReturnState.YES:
                    return HiscoresState.RETURN_TO_MM
                elif self.return_state == HiscoresReturnState.NO:
                    self.return_state = HiscoresReturnState.YES
                    return self.prev_state
            elif (event.key == pygame.K_LEFT and
                  self.return_state == HiscoresReturnState.NO):
                self.return_state = HiscoresReturnState.YES
            elif (event.key == pygame.K_RIGHT and
                  self.return_state == HiscoresReturnState.YES):
                self.return_state = HiscoresReturnState.NO

        return HiscoresState.CONFIRM_RETURN

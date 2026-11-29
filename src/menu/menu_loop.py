from .menu_engine import move_through_menu
from .menu_renderer import MenuRenderer
from .menu_state import Menu, MenuSignal, MenuLabels
from typing import Generic, TypeVar, Any
import pygame
from enum import Enum


S = TypeVar("S")


class MenuLoop(Generic[S]):
    """Runs  a menu until the user confirms an option.

    Ties together a Menu, its renderer and a mapping from menu fields
    to the values they stand for.
    """
    def __init__(self, renderer: MenuRenderer,
                 actions: dict[Enum, S],
                 choice: int | None = None) -> None:
        """Build the menu from the keys of an action mapping.

        ARGS:
            - renderer: Renderer used to draw the menu.
            - actions: MAps each menu field to the value returned when
            it is chosen. A MenuSignal.WINDOW_CLOSED key is not shown
            as a field, but it is used if the window is closed.
            - choice: Index of the field selected at the start.
            Defaults to the first field."""
        self.menu = Menu([k for k in actions if k != MenuSignal.WINDOW_CLOSED])
        self.raw_label = type(self.menu.fields[0]).__name__

        setattr(self.menu, "title", MenuLabels[self.raw_label].value)
        self.mr = renderer
        self.actions = actions
        self.curr_choice = choice

    def run(self) -> Any:
        """Shows the menu and handle input until an opotion is confirmed.
        RETURNS:
            a tuple of (action, selected index): the value mapped to
            the confirmed field, and the index of that field so
            the menu can be reopened at the same position."""
        selected = 0 if self.curr_choice is None else self.curr_choice
        self.menu.selected = selected
        while True:
            for event in pygame.event.get():
                choice = move_through_menu(self.menu,
                                           event,
                                           curr_choice=selected)
                selected = choice[1]
                if choice[0] is not None:
                    return (self.actions[choice[0]], selected)
            self.mr.render(self.menu)

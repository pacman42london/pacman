import pygame
from .menu_state import Menu, MenuSignal
from enum import Enum


def move_through_menu(menu: Menu,
                      event: pygame.event.Event,
                      curr_choice: int
                      ) -> tuple[Enum | None, int]:
    """Apply a pygame event to a menu.
    UP and DOWN move the selection, RETURN confirms the selected field.
    Closing the window is reported as MenuSignal.WINDOW_CLOSED.

    ARGS:
        - menu: Menu to navigate.
        - event: Pygame event to handle
        - curr_choice: Index selected before this event.
    RETURNS:
        A tuple of (choice, selected index). The choice is the confirmed
        field, MenuSignal.WINDOW_CLOSED, or None if nothing was confirmed."""
    if event.type == pygame.QUIT:
        return (MenuSignal.WINDOW_CLOSED, menu.selected)
    elif event.type == pygame.KEYDOWN:
        if event.key == pygame.K_DOWN:
            menu.selected = (menu.selected + 1) % len(menu.fields)
        elif event.key == pygame.K_UP:
            menu.selected = (menu.selected - 1) % len(menu.fields)
        elif event.key == pygame.K_RETURN:
            return (menu.fields[menu.selected], menu.selected)
    return (None, menu.selected)

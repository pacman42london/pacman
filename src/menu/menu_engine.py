import pygame
from .menu_state import Menu, MenuSignal
from enum import Enum


def move_through_menu(menu: Menu,
                      event: pygame.event.Event,
                      curr_choice: int
                      ) -> tuple[Enum, int] | None:
   # print(f"menu.selected: {menu.selected}, type: {type(menu.selected)}, curr_choice: {curr_choice}")
    menu.selected = curr_choice
    if event.type == pygame.QUIT:
        return MenuSignal.WINDOW_CLOSED
    elif event.type == pygame.KEYDOWN:
        if event.key == pygame.K_DOWN:
            menu.selected = (menu.selected + 1) % len(menu.fields)
            #menu.selected = (curr_choice + 1) % len(menu.fields)
        elif event.key == pygame.K_UP:
            menu.selected = (menu.selected - 1) % len(menu.fields)
            #menu.selected = (curr_choice - 1) % len(menu.fields)
        elif event.key == pygame.K_RETURN:
            return (menu.fields[menu.selected], menu.selected)
    return (None, menu.selected)

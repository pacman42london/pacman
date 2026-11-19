import pygame
from .menu_state import Menu

QUIT = "quit"

def move_through_menu(menu: Menu,
                      event: pygame.event.Event
                      ) -> str | None:
    if event.type == pygame.QUIT:
        return QUIT
    elif event.type == pygame.KEYDOWN:
        if event.key == pygame.K_DOWN:
            menu.selected = (menu.selected + 1) % len(menu.fields)
        elif event.key == pygame.K_UP:
            menu.selected = (menu.selected - 1) % len(menu.fields)
        elif event.key == pygame.K_RETURN:
            return menu.fields[menu.selected]
    return None

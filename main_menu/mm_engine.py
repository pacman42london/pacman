import pygame
from .mm_state import Menu
from controller import Session, GameState


def move_through_menu(session: Session, menu: Menu,
                      event: pygame.event.Event) -> None:
    if event.type == pygame.QUIT:
        session.state = GameState.QUIT
    elif event.type == pygame.KEYDOWN:
        if event.key == pygame.K_DOWN:
            menu.selected = (menu.selected + 1) % len(menu.FIELDS)
        elif event.key == pygame.K_UP:
            menu.selected = (menu.selected - 1) % len(menu.FIELDS)
        elif event.key == pygame.K_RETURN:
            field = menu.FIELDS[menu.selected]
            if field == "start_game":
                session.state = GameState.PLAYING
            elif field == "quit":
                session.state = GameState.QUIT

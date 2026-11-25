import pygame


def render_text(text: str, coords: tuple[int | float, int | float],
                font: pygame.font.Font, colour: tuple[int, int, int],
                screen: pygame.Surface, alignment: str = "center") -> None:
    rendered_text = font.render(text, False, colour)
    rect = rendered_text.get_rect()
    setattr(rect, alignment, coords)
    screen.blit(rendered_text, rect)

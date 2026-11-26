import pygame


def render_text(text: str, coords: tuple[int | float, int | float],
                font: pygame.font.Font, text_colour: tuple[int, int, int],
                screen: pygame.Surface, alignment: str = "center",
                background_colour: tuple[int, int, int] | None = None) -> None:
    rendered_text = font.render(text, False, text_colour)
    rect = rendered_text.get_rect()
    setattr(rect, alignment, coords)
    if background_colour:
        pygame.draw.rect(screen, background_colour, rect)
    screen.blit(rendered_text, rect)

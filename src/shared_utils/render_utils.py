import pygame


def render_text(text: str, coords: tuple[int | float, int | float],
                font: pygame.font.Font, text_colour: tuple[int, int, int],
                screen: pygame.Surface, alignment: str = "center",
                background_colour: tuple[int, int, int] | None = None) -> None:
    """
    Renders text in a font, in a position, in a colour on a pygame surface.

    Args:
        text: Text to be rendered.
        coords: Where to render the text on the screen (pixels).
        font: Font in which to render the text (pygame font).
        text_colour: Colour in which to render the text.
        screen: Pygame surface on which to render text.
        alignment: Optional, default center, can align text rect with coords
        by points such as topleft, midleft etc.
        background_colour: Optional, render the text on a background to text.

    Returns:
        None
    """

    rendered_text = font.render(text, False, text_colour)
    rect = rendered_text.get_rect()
    setattr(rect, alignment, coords)
    if background_colour:
        pygame.draw.rect(screen, background_colour, rect)
    screen.blit(rendered_text, rect)

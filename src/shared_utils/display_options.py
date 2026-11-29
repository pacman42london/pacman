from dataclasses import dataclass
from pygame import font


RGB = tuple[int, int, int]
FONT_PATH = "PressStart2P-Regular.ttf"
LEGEND: list[tuple[str, str]] = [
        ("Arrows / a w z s", "Move"),
        ("h", "Help"),
        ("n", "Skip level (cheat mode)"),
        ("tab", "Skip animations"),
        ("space", "Pause game"),
        ("esc", "Mid-game menu"),
        ]
font.init()


@dataclass(frozen=True)
class DisplayOptions:
    """
    Default is dark theme
    """
    screen_width: int = 1280
    screen_height: int = 720
    min_dim: int = min(screen_width, screen_height)
    border_size: int = 50
    hs_border_size: int = min_dim // 7

    menu_font: font.Font = font.Font(FONT_PATH, min_dim // 12)
    title_font: font.Font = font.Font(FONT_PATH, min_dim // 9)
    title_screen_font: font.Font = font.Font(FONT_PATH, min_dim // 5)
    announce_font: font.Font = font.Font(FONT_PATH, min_dim // 7)
    score_font: font.Font = font.Font(FONT_PATH, min_dim // 18)
    hud_font: font.Font = font.Font(FONT_PATH, min_dim // 36)

    background_colour: RGB = (24, 24, 28)
    draw_colour: RGB = (15, 76, 158)
    pacman_colour: RGB = (250, 250, 0)
    text_colour: RGB = (255, 255, 0)
    text_unselected_colour: RGB = (140, 140, 115)
    pacgum_colour: RGB = (245, 158, 11)
    ghost_colours: tuple[RGB, RGB, RGB, RGB] = (
        (255, 192, 203),
        (250, 0, 0),
        (255, 165, 0),
        (0, 255, 255))
    ghost_eyes: RGB = (33, 33, 255)
    ghost_colour_scared: RGB = (15, 76, 158)
    ghost_eyes_scared: RGB = (210, 210, 210)


DARK_THEME = DisplayOptions()


LIGHT_THEME = DisplayOptions(background_colour=(253, 251, 247),
                             draw_colour=(29, 53, 87),
                             pacman_colour=(245, 158, 11),
                             text_colour=(29, 53, 87),
                             text_unselected_colour=(148, 163, 184),
                             pacgum_colour=(217, 119, 6),
                             ghost_colours=(
                                 (219, 39, 119),
                                 (225, 29, 72),
                                 (234, 88, 12),
                                 (2, 132, 199)
                                 ),
                             ghost_eyes=(15, 76, 158),
                             ghost_colour_scared=(15, 76, 158),
                             ghost_eyes_scared=(210, 210, 210))

GREYSCALE = DisplayOptions(background_colour=(190, 190, 190),
                           draw_colour=(45, 50, 60),
                           pacman_colour=(45, 50, 60),
                           text_colour=(45, 50, 60),
                           text_unselected_colour=(115, 120, 130),
                           pacgum_colour=(45, 50, 60),
                           ghost_colours=(
                               (85, 85, 90),
                               (55, 55, 60),
                               (145, 145, 150),
                               (115, 115, 120)
                               ),
                           ghost_eyes=(0, 0, 0),
                           ghost_colour_scared=(0, 0, 0),
                           ghost_eyes_scared=(210, 210, 210))

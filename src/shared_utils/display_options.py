from dataclasses import dataclass, field
from pygame import font
from .resource_paths import resource_path


RGB = tuple[int, int, int]
FONT_PATH = resource_path("PressStart2P-Regular.ttf")
LEGEND: list[tuple[str, str]] = [
        ("Arrows / WASD", "Move"),
        ("h", "Help"),
        ("n", "Skip level (cheat mode)"),
        ("tab", "Skip animations"),
        ("space", "Pause game"),
        ("esc", "Mid-game menu"),
        ]


@dataclass(frozen=True)
class DisplayOptions:
    """
    Stores display configuration options for the game.

    Provides default screen dimensions, font and colour
    settings for a dark theme.
    Can be customised to create different colour themes.

    Attributes:
        screen_width: Width of the game window in pixels.
        screen_height: Height of the game window in pixels.
        min_dim: Smaller of the screen dimensions, used for scaling.
        border_size: Border spacing used for game dispay.
        hs_border_size: Border spacing used on hiscores screens.

        menu_font: Font used for menu text.
        title_font: Font used for screen titles.
        title_screen_font: Font used for the main title screen.
        announce_font: Font for game announcements e.g. countdown, game over.
        score_font: Font used for scores.
        hud_font: Font used for the in-game hud.

        background_colour: Background RGB colour.
        draw_colour: Colour used for maze walls.
        pacman_colour: Pac-Man's RGB colour.
        text_colour: Default text RGB colour.
        text_unselected_colour: Text colour for unselected menu options.
        pacgum_colour: Colour used for pacgums.
        ghost_colours: RGB colours of the four ghosts.
        ghost_eyes: Default ghost eye colour.
        ghost_colour_scared: Ghost colour when scared.
        ghost_eyes_scared: Ghost eye colour when scared.
    """

    screen_width: int = 1280
    screen_height: int = 720
    min_dim: int = min(screen_width, screen_height)
    border_size: int = 50
    hs_border_size: int = min_dim // 7

    menu_font: font.Font = field(init=False)
    title_font: font.Font = field(init=False)
    title_screen_font: font.Font = field(init=False)
    announce_font: font.Font = field(init=False)
    score_font: font.Font = field(init=False)
    hud_font: font.Font = field(init=False)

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

    def __post_init__(self) -> None:
        """
        Initialises the fonts scales to min dim.

        Args:
            None

        Returns:
            None
        """

        font.init()
        object.__setattr__(self, "menu_font",
                           font.Font(FONT_PATH, self.min_dim // 12))
        object.__setattr__(self, "title_font",
                           font.Font(FONT_PATH, self.min_dim // 9))
        object.__setattr__(self, "title_screen_font",
                           font.Font(FONT_PATH, self.min_dim // 5))
        object.__setattr__(self, "announce_font",
                           font.Font(FONT_PATH, self.min_dim // 7))
        object.__setattr__(self, "score_font",
                           font.Font(FONT_PATH, self.min_dim // 18))
        object.__setattr__(self, "hud_font",
                           font.Font(FONT_PATH, self.min_dim // 36))


# Dark theme based on OG Pac-Man uses default options of DisplayOptions.
DARK_THEME = DisplayOptions()

# Light theme with lighter background and dark text. Pac-man and ghosts OG-ish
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

# Greyscale theme. Shades of grey!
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

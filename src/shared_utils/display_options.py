from dataclasses import dataclass


@dataclass(frozen=True)
class DisplayOptions:
    screen_width: int = 1280
    screen_height: int = 720
    dark_mode: bool = False
    border_size: int = 50
    hs_border_size: int = 100

    @property
    def background_colour(self) -> tuple[int, int, int]:
        return (24, 24, 28) if self.dark_mode else (190, 190, 190)

    @property
    def draw_colour(self) -> tuple[int, int, int]:
        return (235, 235, 240) if self.dark_mode else (45, 50, 60)

    @property
    def pacman_colour(self) -> tuple[int, int, int]:
        return (250, 250, 0) if self.dark_mode else (180, 180, 0)

    @property
    def text_colour(self) -> tuple[int, int, int]:
        return (250, 250, 0) if self.dark_mode else (45, 50, 60)

    @property
    def outline_colour(self) -> tuple[int, int, int]:
        return (250, 250, 0) if self.dark_mode else (180, 180, 0)

    @property
    def ghost_colours(self) -> list[tuple[int, int, int]]:
        return ([(250, 0, 0), (0, 255, 255), (255, 165, 0), (255, 192, 203)]
                if self.dark_mode else
                [(200, 0, 0), (0, 150, 150), (190, 85, 0), 	(190, 0, 85)])

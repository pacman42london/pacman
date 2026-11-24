from dataclasses import dataclass


@dataclass(frozen=True)
class DisplayOptions:
    screen_width: int = 1280
    screen_height: int = 720
    dark_mode: bool = True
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
        return (250, 250, 5) if self.dark_mode else (255, 255, 10)

    @property
    def text_colour(self) -> tuple[int, int, int]:
        return (250, 250, 5) if self.dark_mode else (255, 255, 10)

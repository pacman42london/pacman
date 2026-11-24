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
        return (0, 0, 0) if self.dark_mode else (253, 251, 247)

    @property
    def draw_colour(self) -> tuple[int, int, int]:
        return (33, 33, 255) if self.dark_mode else (29, 53, 87)

    @property
    def pacman_colour(self) -> tuple[int, int, int]:
        return (250, 250, 0) if self.dark_mode else (245, 158, 11)

    @property
    def text_colour(self) -> tuple[int, int, int]:
        return (255, 255, 255) if self.dark_mode else (245, 158, 11)

    @property
    def ghost_pupil_colour(self) -> tuple[int, int, int]:
        return (33, 33, 255) if self.dark_mode else (245, 158, 11)

    @property
    def pacgum_colour(self) -> tuple[int, int, int]:
        return (255, 184, 151) if self.dark_mode else (217, 119, 6)

    @property
    def ghost_colours(self) -> list[tuple[int, int, int]]:
        return ([(250, 0, 0), (0, 255, 255), (255, 184, 82), (255, 184, 255)]
                if self.dark_mode else
                [(225, 29, 72), (219, 39, 119),
                 (2, 132, 199), (234, 88, 12)])

from dataclasses import dataclass
from enum import Enum
from .session import Direction, Grid
from typing import Optional


class GameState(Enum):
    MENU = "menu"
    PLAYING = "playing"
    PAUSED = "paused"
    GAME_OVER = "game_over"
    QUIT = "quit"
    LEVEL_COMPLETE = "level_complete"
    BACK_TO_MAIN_MENU = "back_to_main_menu"


class GhostMode(Enum):
    CHASE = "chase"
    FRIGHTENED = "frightened"
    EATEN = "eaten"
    EXPOSED = "exposed"


@dataclass
class Character:
    cell: tuple[int, int]
    prev_cell: tuple[int, int]
    direction: Direction
    move_interval:  float
    acc: float

    @property
    def progress(self) -> float:
        test = min(self.acc / self.move_interval, 1)
        # print(self.acc, self.move_interval, "test: ", test)
        return test


@dataclass
class Player(Character):
    wanted_direction: Optional[Direction] = None


@dataclass
class Ghost(Character):
    home: tuple[int, int] = (0, 0)
    mode: GhostMode = GhostMode.CHASE
    respawn_time: float = 2.0
    exposed_time: float = 5.0
    points_per_ghost: int = 50
    respawn_at: float = 0
    exposed_until: float = 0



@dataclass
class World:
    grid: Grid
    player: Player
    ghosts: list[Ghost]
    pacgums: set[tuple[int, int]]
    super_pacgums: set[tuple[int, int]]
    time_left: float
    pt_per_pacgum: int
    pt_per_s_pacgum: int
    level: int
    level_score: int


@dataclass
class Session:
    world: World
    state: GameState = GameState.MENU
    score: int = 0
    lives: int = 3
    levels_completed: int = 0

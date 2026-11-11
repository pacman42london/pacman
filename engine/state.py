from dataclasses import dataclass
from enum import Enum, auto
from .session import Direction, Grid


class Keystroke(Enum):
    MOVE_NORTH = auto()
    MOVE_WEST = auto()
    MOVE_SOUTH = auto()
    MOVE_EAST = auto()
    PAUSE = None
    START = None
    QUIT_TO_MENU = None
    CHEAT = None


class GameState(Enum):
    MENU = "menu"
    PLAYING = "playing"
    PAUSED = "paused"
    GAME_OVER = "game_over"


class GhostMode(Enum):
    CHASE = "chase"
    FRIGHTENED = "frightened"
    EATEN = "eaten"


@dataclass
class Character:
    cell: tuple[int, int]
    prev_cell: tuple[int, int]
    direction: Direction
    move_interval:  float
    acc: float

    @property
    def progress(self) -> float:
        return min(self.acc / self.move_interval, 1.0)


@dataclass
class Player(Character):
    wanted_direction: Direction | None = None


@dataclass
class Ghost(Character):
    home: tuple[int, int] = (0, 0)
    mode: GhostMode = GhostMode.CHASE
    respawn_timer: float = 0.0


@dataclass
class World:
    grid: Grid
    player: Player
    ghosts: list[Ghost]
    pellets: set[tuple[int, int]]
    super_pellets: set[tuple[int, int]]
    time_left: float


@dataclass
class Session:
    world: World
    state: GameState = GameState.MENU
    score: int = 0
    lives: int = 3
    level: int = 1

import pygame
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional
from preprocessors import Maze


class GameState(Enum):
    MENU = "menu"
    PLAYING = "playing"
    PAUSED = "paused"
    GAME_OVER = "game_over"
    QUIT = "quit"
    LEVEL_COMPLETE = "level_complete"
    BACK_TO_MENU = "back_to_main_menu"
    CHEAT_MODE = "cheat_mode"
    CONFIRM_RET_MM = "confirm_return_to_main_menu"
    CONFIRM_QUIT = "confirm_quit"
    LEGEND = "legend"


class GhostMode(Enum):
    CHASE = "chase"
    FRIGHTENED = "frightened"
    EATEN = "eaten"
    EXPOSED = "exposed"


class Direction(Enum):
    NORTH = (0, -1)
    SOUTH = (0, 1)
    EAST = (1, 0)
    WEST = (-1, 0)

    @property
    def dx(self) -> int:
        return self.value[0]

    @property
    def dy(self) -> int:
        return self.value[1]

    def apply(self, cell: tuple[int, int],
              steps: int = 1) -> tuple[int, int]:
        dx, dy = self.value
        return (cell[0] + dx * steps, cell[1] + dy * steps)


@dataclass(frozen=True)
class Grid:
    maze: Maze

    @property
    def width(self) -> int:
        return self.maze.width

    @property
    def height(self) -> int:
        return self.maze.height

    def can_move(self, x: int, y: int, d: Direction) -> bool:
        if not (x >= 0 and x < self.width and y >= 0 and y < self.height):
            return False
        c = self.maze.cells[y][x]
        return not {Direction.NORTH: c.north, Direction.EAST: c.east,
                    Direction.SOUTH: c.south, Direction.WEST: c.west}[d]

    def can_move_cheatmode(self, x: int, y: int, d: Direction) -> bool:
        dx, dy = {
                Direction.NORTH: (0, -1),
                Direction.EAST: (1, 0),
                Direction.SOUTH: (0, 1),
                Direction.WEST: (-1, 0),
                }[d]
        nx, ny = dx + x, dy + y
        return 0 <= nx < self.width and 0 <= ny < self.height

    def is_sealed(self, x: int, y: int) -> bool:
        c = self.maze.cells[y][x]
        return c.north and c.east and c.south and c.west

    def reachable_from(self, start: tuple[int, int]) -> set[tuple[int, int]]:
        seen, todo = {start}, [start]
        while todo:
            x, y = todo.pop()
            for d in Direction:
                nxt = (x + d.dx, y + d.dy)
                if self.can_move(x, y, d) and nxt not in seen:
                    seen.add(nxt)
                    todo.append(nxt)

        return seen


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


class Personality(Enum):
    PINKY = "pinky"
    BLINKY = "blinky"
    CLYDE = "clyde"
    INKY = "inky"


@dataclass
class Ghost(Character):
    personality: Personality
    home: tuple[int, int] = (0, 0)
    mode: GhostMode = GhostMode.CHASE
    previous_mode: GhostMode = GhostMode.CHASE
    respawn_time: float = 2.0
    exposed_time: float = 5.0
    points_per_ghost: int = 50
    respawn_left: float = 0
    exposed_left: float = 0
    base_move_interval: float = field(init=False)

    def __post_init__(self) -> None:
        self.base_move_interval = self.move_interval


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
    prev_state: GameState = GameState.MENU
    score: int = 0
    lives: int = 3
    levels_completed: int = 0
    animation_on: bool = True
    legend: bool = False


KEY_TO_D = {
        pygame.K_LEFT: Direction.WEST,
        pygame.K_RIGHT: Direction.EAST,
        pygame.K_UP: Direction.NORTH,
        pygame.K_DOWN: Direction.SOUTH,
        pygame.K_a: Direction.WEST,
        pygame.K_d: Direction.EAST,
        pygame.K_w: Direction.NORTH,
        pygame.K_s: Direction.SOUTH,
        }


OPPOSITE_D = {
    Direction.NORTH: Direction.SOUTH,
    Direction.EAST: Direction.WEST,
    Direction.SOUTH: Direction.NORTH,
    Direction.WEST: Direction.EAST,
}

MAX_DT = 0.1

import pygame
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional
from preprocessors import Maze


class GameState(Enum):
    """States a game session can be in."""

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
    """Behaviour modes of ghosts.
    CHASE: hunting the player; touching it costs life.
    EXPOSED: vulnerable after a super pacgum; can be eaten.
    EATEN: sent home and waiitng to respawn.
    """

    CHASE = "chase"
    FRIGHTENED = "frightened"
    EATEN = "eaten"
    EXPOSED = "exposed"


class Direction(Enum):
    """The 4 grid direction, stored as (dx, dy) offsets.
    The y axis points down, so NORTH is (0, -1).
    """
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
        """Get the cell reached by moving from a cell in this direction.

        ARGS:
            - cell: Starting (x, y) cell.
            - steps: Number of cells to move.

        RETURNS:
            The resulting (x, y) cell. Not checked against grid bounds
            or walls."""
        dx, dy = self.value
        return (cell[0] + dx * steps, cell[1] + dy * steps)


@dataclass(frozen=True)
class Grid:
    """Read only view of a maze used for movement and reachability checks.
    ATTRIBUTES:
        - maze: Parsed maze and holding the cells and their walls.
    """
    maze: Maze

    @property
    def width(self) -> int:
        return self.maze.width

    @property
    def height(self) -> int:
        return self.maze.height

    def can_move(self, x: int, y: int, d: Direction) -> bool:
        """Check whether a character can leave a cell in a direction.
        ARGS:
            - x: Column of the current cell.
            - y: Row of the current cell.
            - d: direction to move in.
        RETURNS:
            True if the cell is inside the grid and has no wall
            on the side
        """
        if not (x >= 0 and x < self.width and y >= 0 and y < self.height):
            return False
        c = self.maze.cells[y][x]
        return not {Direction.NORTH: c.north, Direction.EAST: c.east,
                    Direction.SOUTH: c.south, Direction.WEST: c.west}[d]

    def can_move_cheatmode(self, x: int, y: int, d: Direction) -> bool:
        """Checks whether a move is allowed in cheat mode."""
        dx, dy = {
                Direction.NORTH: (0, -1),
                Direction.EAST: (1, 0),
                Direction.SOUTH: (0, 1),
                Direction.WEST: (-1, 0),
                }[d]
        nx, ny = dx + x, dy + y
        return 0 <= nx < self.width and 0 <= ny < self.height

    def is_sealed(self, x: int, y: int) -> bool:
        """Check whether a cell is closed on all four sides."""
        c = self.maze.cells[y][x]
        return c.north and c.east and c.south and c.west

    def reachable_from(self, start: tuple[int, int]) -> set[tuple[int, int]]:
        """Find every cell that can be reached from a starting cell."""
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
    """
    Base for anything that moves on the grid, one cell at a time.

    ATTRIBUTES:
        - cell: Cell the character currently occupies.
        - prev_cell: Cell it occupied before its last step.
        - direction: Direction of its last step.
        - move_interval: Seconds between two steps.
        - acc: Time accumulated since the last step, in seconds.
    """
    cell: tuple[int, int]
    prev_cell: tuple[int, int]
    direction: Direction
    move_interval:  float
    acc: float

    @property
    def progress(self) -> float:
        """
        Fraction of the current step already elapsed, from 0 to 1.

        Used to draw the character between prev_cell and cell.
        """
        test = min(self.acc / self.move_interval, 1)
        # print(self.acc, self.move_interval, "test: ", test)
        return test


@dataclass
class Player(Character):
    """
    The player-controlled character.

    ATTRIBUTES:
         - wanted_direction: Direction requested by the keyboard,
         applied on the next step if the move is possible.
         None if no input.
    """
    wanted_direction: Optional[Direction] = None


class Personality(Enum):
    """Ghost personalities, each with its own way of picking a target."""
    PINKY = "pinky"
    BLINKY = "blinky"
    CLYDE = "clyde"
    INKY = "inky"


@dataclass
class Ghost(Character):
    """
    A ghost, with its targeting personality and mode timers.

    ATTRIBUTES:
        - personality: Decides which cell the ghost aims for.
        - home: Cell the ghost starts in and returns to when eaten.
        - mode: Current behaviour mode.
        - previous_mode: Mode before the last change, used to detect
            the first step after becoming exposed.
        - respawn_time: Seconds an eaten ghost waits before respawning.
        - exposed_time: Seconds a ghost stays exposed.
        - points_per_ghost: Points awarded for eating this ghost.
        - respawn_left: Seconds left before respawning.
        - exposed_left: Seconds left in exposed mode.
        - base_move_interval: Normal move interval, kept so the speed
            can be restored after being slowed down.
    """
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
        """Remember the initial move interval as the base speed."""
        self.base_move_interval = self.move_interval


@dataclass
class World:
    """
    Everything that makes up one level in progress.

    ATTRIBUTES:
        - grid: Maze layout of the level.
        - player: The player character.
        - ghosts: Ghosts in the level.
        - pacgums: Cells still holding a pacgum.
        - super_pacgums: Cells still holding a super pacgum.
        - time_left: Seconds left before the level times out.
        - pt_per_pacgum: Points for eating a pacgum.
        - pt_per_s_pacgum: Points for eating a super pacgum.
        - level: Number of the level, starting at 1.
        - level_score: Points earned so far in this level.
    """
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
    """
    State of a whole playthrough, carried across levels.

    ATTRIBUTES:
        - world: The level currently being played.
        - state: Current game state.
        - prev_state: State before the last change, used to resume.
        - score: Total score banked from finished levels.
        - lives: Lives remaining.
        - levels_completed: Number of levels finished.
        - animation_on: Whether countdowns and animations are played.
        - legend: Whether the legend is shown.
    """
    world: World
    state: GameState = GameState.MENU
    prev_state: GameState = GameState.MENU
    score: int = 0
    lives: int = 3
    levels_completed: int = 0
    animation_on: bool = True
    legend: bool = False


# Keyboard keys (arrows and WASD) mapped to movement directions.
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


# Each direction mapped to its reverse.
OPPOSITE_D = {
    Direction.NORTH: Direction.SOUTH,
    Direction.EAST: Direction.WEST,
    Direction.SOUTH: Direction.NORTH,
    Direction.WEST: Direction.EAST,
}

# Upper bound on a frame's time step, in seconds.
MAX_DT = 0.1

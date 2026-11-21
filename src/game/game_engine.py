from preprocessors import MazeGenerator, MazeAdapter, Config
from .session import Grid, Direction
from .state import Ghost, Player, World, Session, GameState, GhostMode
import pygame
from typing import Any
from random import choice
import time


def nearest_target(grid: Grid,
                   target: tuple[int, int]) -> tuple[int, int]:
    """Return the unsealed cell closest (Manhattan distance) to target."""
    cx, cy = target
    best_cell = target
    best_dist = grid.width + grid.height
    for y in range(grid.height):
        for x in range(grid.width):
            if grid.is_sealed(x, y):
                continue
            dist = abs(x - cx) + abs(y - cy)
            if dist < best_dist:
                best_dist = dist
                best_cell = (x, y)
    return best_cell


def find_spawn(grid: Grid) -> tuple[int, int]:
    """
    Return the most central, unsealed coordinates for a Player spawn.
    """
    return nearest_target(grid, (grid.width // 2, grid.height // 2))


def find_corners(grid: Grid) -> list[tuple[int, int]]:
    """
    Return the four corner cells, each snapped to the nearest
    unsealed cell if the true corner is a wall.
    """
    w, h = grid.width - 1, grid.height - 1
    return [nearest_target(grid, c) for c in [(0, 0), (w, 0), (0, h), (w, h)]]


def pacgums_placement(grid: Grid,
                      corners: list[tuple[int, int]],
                      spawn: tuple[int, int]) -> set[tuple[int, int]]:
    """
    Return a set of all unsealed coordinates, excluding corners and spawn.
    """
    placement: set[tuple[int, int]] = set()
    for y in range(grid.height):
        for x in range(grid.width):
            if grid.is_sealed(x, y) or ((x, y) in corners) or (x, y) == spawn:
                continue
            placement.add((x, y))
    return placement


def build_world(conf: "Config", level: int) -> World:
    """
    Return a World object containing grid, Player object, Ghost list,
    pacgums set, super_pacgums set and time left set to 90 seconds.
    """
    by_lvl = {ele.level: ele for ele in conf.levels}

    lvl = by_lvl[level]
    maze_gen = MazeGenerator(size=(lvl.width,
                                   lvl.height),
                             seed=conf.seed)
    grid = Grid(MazeAdapter().output_maze_walls(maze_gen.maze))
    spawn: tuple[int, int] = find_spawn(grid)
    corners: list[tuple[int, int]] = find_corners(grid)
    player = Player(spawn, spawn, Direction.WEST, 0.25, 0.0)
    g_meta_d = [dict(ghost) for ghost in lvl.ghosts]
    ghosts = [Ghost(c, c, Direction.NORTH, 1, 0.0, home=c)
              for c in corners]
    for ghost, meta in zip(ghosts, g_meta_d):
        for k, v in meta.items():
            setattr(ghost, k, v)
    super_pacgums = set(corners)
    pacgums = pacgums_placement(grid, corners, spawn)
    return World(
            grid=grid,
            player=player,
            ghosts=ghosts,
            pacgums=pacgums,
            super_pacgums=super_pacgums,
            time_left=conf.level_max_time,
            pt_per_pacgum=lvl.points_per_pacgum,
            pt_per_s_pacgum=lvl.points_per_super_pacgum,
            level=lvl.level,
            level_score=0
            )


def handle_keystroke(session: Session, events: Any) -> None:
    d = Direction
    player = session.world.player
    state = session.state
    if events and events[0].type == pygame.KEYDOWN:
        event = events[0]
        if state == GameState.PLAYING and event.key == pygame.K_LEFT:
            player.wanted_direction = d.WEST
        elif state == GameState.PLAYING and event.key == pygame.K_RIGHT:
            player.wanted_direction = d.EAST
        elif state == GameState.PLAYING and event.key == pygame.K_UP:
            player.wanted_direction = d.NORTH
        elif state == GameState.PLAYING and event.key == pygame.K_DOWN:
            player.wanted_direction = d.SOUTH
        elif state == GameState.PLAYING and event.key == pygame.K_SPACE:
            session.state = GameState.PAUSED
        elif state == GameState.PAUSED and event.key == pygame.K_SPACE:
            session.state = GameState.PLAYING
        # Currently ESCAPE/QUIT returns to Menu view
        elif event.key == pygame.K_ESCAPE:
            session.state = GameState.QUIT
        elif event.key == pygame.K_m:
            session.state = GameState.MENU


def check_ghost_status(session: Session) -> None:
    player = session.world.player
    for ghost in session.world.ghosts:
        if ghost.mode == GhostMode.EXPOSED:
            if ghost.exposed_time <= time.time():
                ghost.mode = GhostMode.CHASE
        if ghost.mode == GhostMode.EATEN:
            if ghost.respawn_time <= time.time():
                ghost.mode = GhostMode.CHASE
            continue
        same_cell = ghost.cell == player.cell
        swapped = (ghost.cell == player.prev_cell
                   and ghost.prev_cell == player.cell)
        if (same_cell or swapped) and ghost.mode == GhostMode.EXPOSED:
            ghost.mode = GhostMode.EATEN
            ghost.cell = ghost.home
            ghost.prev_cell = ghost.home
            session.world.level_score += ghost.points_per_ghost
            ghost.respawn_time += time.time()


def step_player(session: Session) -> None:
    player = session.world.player
    wanted = player.wanted_direction
    x, y = player.cell
    grid = session.world.grid
    pacgums = session.world.pacgums
    super_pacgums = session.world.super_pacgums

    player.prev_cell = player.cell
    if wanted is not None and grid.can_move(x, y, wanted):
        player.direction = wanted
        player.cell = player.direction.apply(player.cell)
        if bool(pacgums) and player.cell in pacgums:
            pacgums.remove(player.cell)
            session.world.level_score += session.world.pt_per_pacgum
        elif not bool(pacgums):
            # print("pacgums set empty")
            session.state = GameState.LEVEL_COMPLETE
        elif player.cell in super_pacgums:
            super_pacgums.remove(player.cell)
            session.world.level_score += session.world.pt_per_s_pacgum

            for ghost in session.world.ghosts:
                if ghost.home == player.cell:
                    ghost.mode = GhostMode.EXPOSED
                    ghost.exposed_time += time.time()

    player.wanted_direction = None
    check_ghost_status(session)
    # print("STEP_PLAYER session.mode: ", session.state)

def danger_cells(g_loc, p_loc):
    gx, gy = g_loc
    px, py = p_loc
    if gx == px:
        step = 1 if py > gy else -1
        return [(gx, y) for y in range(gy, py + step, step)]
    elif gy == py:
        step = 1 if px > gx else -1
        return [(x, gy) for x in range(gx, px + step, step)]
    return []


def step_ghost(session: Session) -> None:
    ghosts = session.world.ghosts
    grid = session.world.grid
    for ghost in ghosts:
        if ghost.mode == GhostMode.EATEN:
            continue
        x, y = ghost.cell
        ghost.prev_cell = ghost.cell
        available_moves = [direction for direction in Direction
                           if grid.can_move(x, y, direction)]
        if ghost.mode == GhostMode.EXPOSED:
            px, py = session.world.player.prev_cell
            # print("Avail moves: ", available_moves)
            # print(f"Ghost loc: {x, y}, player loc: {px, py} - GhostMode: {ghost.mode}")
            danger_zone = set(danger_cells((x, y), session.world.player.cell))
            safe_moves = [d for d in available_moves
                          if d.apply((x, y)) not in danger_zone]
            # print(f"danger zone: {danger_zone}\nsafe_moves: {safe_moves}")
            if safe_moves:
                available_moves = safe_moves

            """
            for zone in danger_zone:
                for danger in dangers:
                    print("Danger?? ", danger, danger == zone)
            """
            #print("BEFORE available moves: ", available_moves)
            #available_moves = list(set(available_moves) - set(danger_zone))
            #print("AFTER available moves: ", available_moves)
            """
                for ele in range(val):
                    danger_zone = [direction for direction in Direction
                                   if grid.can_move(ele - x, y, direction)]
                    print("danger_zone: ", danger_zone)
                print("BEFORE available: ", available_moves)
                print("AFTER available: ", available_moves)
            """

        if available_moves:
            ghost.direction = choice(available_moves)
            ghost.cell = ghost.direction.apply(ghost.cell)


def update(session: Session, dt: float) -> None:
    if session.state != GameState.PLAYING:
        return
    player = session.world.player
    player.acc += dt
    # while player.acc >= player.move_interval:
    #     step(session)
    #     player.acc -= player.move_interval


"""
if __name__ == "__main__":
    config = Parser().parse_config("config.json")
    build_world(config, 2)
"""

from preprocessors import MazeGenerator, MazeAdapter, Config
from .game_utils import (Grid, Direction, Ghost, Player, World,
                         Session, GameState, GhostMode, KEY_TO_D, MAX_DT,
                         OPPOSITE_D, Personality)
import pygame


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
    lvl = by_lvl.get(level, None)
    if lvl is None:
        print("Level passed is not listed in the config. Using default level")
        lvl = by_lvl.get(conf.levels[-1].level)

    maze_gen = MazeGenerator(size=(lvl.width,
                                   lvl.height),
                             seed=conf.seed)
    grid = Grid(MazeAdapter().output_maze_walls(maze_gen.maze))
    spawn: tuple[int, int] = find_spawn(grid)
    corners: list[tuple[int, int]] = find_corners(grid)
    player = Player(spawn, spawn, Direction.WEST, 0.25, 0.0)
    g_meta_d = [dict(ghost) for ghost in lvl.ghosts]
    ghosts = [Ghost(c, c, Direction.NORTH,
                    ghost['move_interval'], 0.0, personality, home=c)
              for (ghost, personality, c) in
              zip(g_meta_d, PERSONALITY_TARGETS, corners)]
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


def handle_keystroke(session: Session, events: pygame.event.Event) -> None:
    """
    Processes keyboard input and updates session state and player intent.

    KEYDOWN events are handled depending on the current state,
    so direction keys set the player's wanted directions,
    SPACE toggles pause, H toggles legend, ESC opens the menu,
    N skips the lvl and TAB toggles the animation.

    ARGS:
    - session: Current game session
    - events: pygame events collected this frame
    """
    state = session.state
    keys_pressed: list[pygame.event.Event] = []
    for event in events:
        if event.type != pygame.KEYDOWN:
            continue
        if state in (GameState.PLAYING,
                     GameState.CHEAT_MODE) and event.key in KEY_TO_D:
            session.world.player.wanted_direction = KEY_TO_D[event.key]
            keys_pressed.append(event)
        elif state in (GameState.PLAYING,
                       GameState.CHEAT_MODE) and event.key == pygame.K_SPACE:
            session.prev_state = state
            session.state = GameState.PAUSED
        elif state in (GameState.PLAYING,
                       GameState.CHEAT_MODE) and event.key == pygame.K_h:
            session.prev_state = state
            session.state = GameState.LEGEND
        elif state == GameState.PAUSED and event.key == pygame.K_SPACE:
            session.state = session.prev_state
        elif state == GameState.LEGEND and event.key == pygame.K_h:
            session.state = session.prev_state
        elif event.key == pygame.K_ESCAPE:
            session.prev_state = state
            session.state = GameState.MENU
        elif state == GameState.CHEAT_MODE and event.key == pygame.K_n:
            session.prev_state = state
            session.state = GameState.LEVEL_COMPLETE
        elif event.key == pygame.K_TAB:
            session.animation_on = not session.animation_on

    if keys_pressed == []:
        last_wanted_direction = session.world.player.wanted_direction
        keys = pygame.key.get_pressed()
        n_key_held = 0
        for key in KEY_TO_D:
            if keys[key]:
                session.world.player.wanted_direction = KEY_TO_D[key]
                n_key_held += 1
        if n_key_held > 1:
            session.world.player.wanted_direction = last_wanted_direction


def lose_life(session: Session) -> None:
    """Remove one life and either end the game or reset positions.

    ARGS:
        - session: Current game session, modified in place.
    """
    session.lives -= 1
    if session.lives <= 0:
        session.score += session.world.level_score
        session.prev_state = session.state
        session.state = GameState.GAME_OVER
        return
    player = session.world.player
    spawn = find_spawn(session.world.grid)
    player.cell = spawn
    player.prev_cell = spawn
    player.acc = 0.0
    player.wanted_direction = None
    for ghost in session.world.ghosts:
        ghost.cell = ghost.home
        ghost.prev_cell = ghost.home
        ghost.acc = 0.0


def check_ghost_status(session: Session) -> None:
    """
    Detect and resolve conllisions between player and ghosts.

    A collision occurs when a ghost shares the player's cell, or
    when the two swapped cells during the last step (passed through
    each other)
    An EXPOSED ghost is eaten: it returns home, starts its
    respawn time and player gets its points.
    A CHASE ghost costs the player a life, unless cheat mode is active.
    EATEN ghosts are ignored.

    ARGS:
        - session: Current game session, modified in place.

    """
    player = session.world.player
    for ghost in session.world.ghosts:
        if ghost.mode == GhostMode.EATEN:
            continue
        same_cell = ghost.cell == player.cell
        swapped = (ghost.cell == player.prev_cell
                   and ghost.prev_cell == player.cell)
        if not (same_cell or swapped):
            continue

        if ghost.mode == GhostMode.EXPOSED:
            ghost.mode = GhostMode.EATEN
            ghost.cell = ghost.home
            ghost.prev_cell = ghost.home
            ghost.acc = 0.0
            session.world.level_score += ghost.points_per_ghost
            ghost.respawn_left = ghost.respawn_time
        elif (ghost.mode == GhostMode.CHASE
              and session.state != GameState.CHEAT_MODE):
            lose_life(session)
            return


def step_player(session: Session) -> None:
    """Advance the player one cell at the time and resolve what they land on.

    Moves the player in the wanted direction if the grid allows it (unless,
    the game is in CHEAT_MODE)
    Eating a pacgum adds to the lvl score; eating a super pacgum
    also puts every non-eaten ghost into EXPOSED mode, slows it down
    and start its exposed timer. When no pacgum of either type is left,
    the level score is banked and the state swtiches to LEVEL_COMPLETE.

    ARGS:
        - session: Current game session, modified in place"""
    player = session.world.player
    wanted = player.wanted_direction
    x, y = player.cell
    grid = session.world.grid
    pacgums = session.world.pacgums
    super_pacgums = session.world.super_pacgums

    player.prev_cell = player.cell
    if (session.state == GameState.CHEAT_MODE and wanted is not None
            and grid.can_move_cheatmode(x, y, wanted)):
        player.direction = wanted
        player.cell = player.direction.apply(player.cell)
    elif (session.state == GameState.PLAYING
          and wanted is not None
          and grid.can_move(x, y, wanted)):
        player.direction = wanted
        player.cell = player.direction.apply(player.cell)
    if player.cell in pacgums:
        pacgums.remove(player.cell)
        session.world.level_score += session.world.pt_per_pacgum
    elif player.cell in super_pacgums:
        super_pacgums.remove(player.cell)
        session.world.level_score += session.world.pt_per_s_pacgum
        for ghost in session.world.ghosts:
            if ghost.mode != GhostMode.EATEN:
                ghost.mode = GhostMode.EXPOSED
                ghost.previous_mode = GhostMode.CHASE
                ghost.move_interval = 1.5 * ghost.base_move_interval
                ghost.exposed_left = ghost.exposed_time
    if not pacgums and not super_pacgums:
        session.score += session.world.level_score
        session.prev_state = session.state
        session.state = GameState.LEVEL_COMPLETE

    player.wanted_direction = None
    check_ghost_status(session)


def danger_cells(g_loc, p_loc):
    """List the cells in the straight line between a ghost and the player.
    ARGS:
        - g_loc: Ghost position as an (x, y) cell.
        - p_loc: Player position as an (x, y) cell.

    RETURNS:
        Cells from the ghost to th eplayer, both ends included, if
        they share a row or column. Empty list otherwise.
    """
    gx, gy = g_loc
    px, py = p_loc
    if gx == px:
        step = 1 if py > gy else -1
        return [(gx, y) for y in range(gy, py + step, step)]
    elif gy == py:
        step = 1 if px > gx else -1
        return [(x, gy) for x in range(gx, px + step, step)]
    return []


def step_ghost(session: Session, ghost) -> None:
    """Advance a ghost by one cell based on its current mode.

    Ghosts cannot reverse direction unless they are in a dead end.

    ARGS:
        - session: current game session, modified in place.
        - ghost: Ghost to move.
    """
    grid = session.world.grid
    x, y = ghost.cell
    ghost.prev_cell = ghost.cell
    available_moves = [direction for direction in Direction
                       if grid.can_move(x, y, direction)]
    opposite_direction = OPPOSITE_D[ghost.direction]
    if (len(available_moves) > 1 and
            opposite_direction in available_moves):
        available_moves.remove(opposite_direction)
    if ghost.mode == GhostMode.EXPOSED:
        if ghost.previous_mode != GhostMode.CHASE:
            danger_zone = set(danger_cells((x, y), session.world.player.cell))
            safe_moves = [d for d in available_moves
                          if d.apply((x, y)) not in danger_zone]
            if safe_moves:
                available_moves = safe_moves
        else:
            if opposite_direction in available_moves:
                available_moves = [opposite_direction]
            ghost.previous_mode = GhostMode.EXPOSED
    if available_moves:
        ghost.direction = choose_ghost_move(ghost,
                                            session.world, available_moves)
        ghost.cell = ghost.direction.apply(ghost.cell)
    check_ghost_status(session)


def choose_ghost_move(ghost: Ghost,
                      world: World,
                      available_moves: list[Direction]
                      ) -> Direction:
    """
    Pick ghost move based on euclidean distance to target cell.

    Args:
        ghost: Ghost for which to select move.
        world: World status to get info like pac-man and ghost positions.
        available_moves: Directions in which ghost can move.

    Returns:
        Direction in which ghost should move.
    """

    target_cell = PERSONALITY_TARGETS[ghost.personality](world)
    return min(available_moves, key=lambda d:
               ((target_cell[0] - d.apply(ghost.cell)[0]) ** 2 +
                (target_cell[1] - d.apply(ghost.cell)[1]) ** 2) ** 0.5)


def update(session: Session, dt: float) -> None:
    """
    Advance the game simulation by one frame.

    Does nothing unless the state is PLAYING or CHEAT_MODE.
    The time step is capped at MAX_DT to avoid large jumps after
    a stall. If the lvl timer has run out, the level score is banked
    and the game state switches to GAME_OVER;
    otherwise the timer is decremented and the entities are stepped.

    ARGS:
        - session: Current game session, modified in place.
        - dt: Time elapsed since the previous frame, in seconds.
    """
    if session.state not in (GameState.PLAYING, GameState.CHEAT_MODE):
        return
    dt = min(dt, MAX_DT)
    world = session.world
    if world.time_left <= 0:
        session.score += session.world.level_score
        session.prev_state = session.state
        session.state = GameState.GAME_OVER
        return
    world.time_left -= dt
    for idx, ghost in enumerate(session.world.ghosts):
        if ghost.mode == GhostMode.EXPOSED:
            ghost.exposed_left -= dt
            if ghost.exposed_left <= 0:
                ghost.move_interval = ghost.base_move_interval
                ghost.mode = GhostMode.CHASE
                ghost.previous_mode = ghost.mode
        elif ghost.mode == GhostMode.EATEN:
            ghost.respawn_left -= dt
            if ghost.respawn_left <= 0:
                ghost.move_interval = ghost.base_move_interval
                ghost.mode = GhostMode.CHASE
                ghost.previous_mode = ghost.mode
                ghost.acc = 0.0

    player = world.player
    player.acc += dt
    while (player.acc >= player.move_interval
           and session.state in (GameState.PLAYING,
                                 GameState.CHEAT_MODE)):
        player.acc -= player.move_interval
        step_player(session)
    for ghost in world.ghosts:
        if ghost.mode == GhostMode.EATEN:
            continue
        ghost.acc += dt
        while (ghost.acc >= ghost.move_interval
               and session.state in (GameState.PLAYING,
                                     GameState.CHEAT_MODE)):
            ghost.acc -= ghost.move_interval
            step_ghost(session, ghost)


def blinky_target(world: World) -> tuple[int, int]:
    """
    Get Blinky's target cell (pacman position).

    Args:
        world: World status including character positions.

    Returns:
        Blinky's target cell.
    """
    return world.player.cell


def pinky_target(world: World) -> tuple[int, int]:
    """
    Get Pinky's target cell (4 cells in front of Pac-man's cell).

    Args:
        world: World status including character positions.

    Returns:
        Pinky's target cell.
    """
    return (world.player.direction.apply(
        world.player.cell, steps=4))


def inky_target(world: World) -> tuple[int, int]:
    """
    Get Inky's target cell (between Blinky and 2 cells in front of Pac-man).

    Args:
        world: World status including character positions.

    Returns:
        Inky's target cell.
    """
    x1, y1 = world.player.direction.apply(world.player.cell, steps=2)
    x2, y2 = world.ghosts[1].cell
    return ((x1 + x2) // 2, (y1 + y2) // 2)


def clyde_target(world: World) -> tuple[int, int]:
    """
    Get Clyde's target cell (Pac-man or Clyde's corner if Pac-man within 8).

    Args:
        world: World status including character positions.

    Returns:
        Clyde's target cell.
    """
    if ((world.player.cell[0] - world.ghosts[2].cell[0]) ** 2 +
            (world.player.cell[1] - world.ghosts[2].cell[1]) ** 2) ** 0.5 > 8:
        return world.player.cell
    else:
        return world.ghosts[2].home


# Maps Personalities to their corresponding target_cell functions.
PERSONALITY_TARGETS = {
    Personality.PINKY: pinky_target,
    Personality.BLINKY: blinky_target,
    Personality.CLYDE: clyde_target,
    Personality.INKY: inky_target
}

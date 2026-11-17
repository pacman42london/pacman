from preprocessors import Parser
from game import (GameState, build_world, handle_keystroke,
                  step_player, step_ghost, Session, GameRenderer)
import pygame
import time


def game_loop(config_file: str, screen: pygame.Surface,
              screen_dimensions: tuple[int, int]) -> None:
    config = Parser().parse_config(config_file)

    session = Session(build_world(config, 1), GameState.PLAYING)

    gr = GameRenderer(screen, screen_dimensions)
    gr.setup_maze(session.world)
    gr.render_game(session)

    player_move_interval = session.world.player.move_interval
    ghost_move_interval = session.world.ghosts[0].move_interval
    render_interval = player_move_interval/8
    start_time = time.time()
    last_player_move = start_time
    last_ghost_move = start_time
    last_render = start_time
    game_time = session.world.time_left
    events = []

    while session.world.time_left >= 0:

        if session.state == GameState.MENU:
            break

        events += pygame.event.get()
        handle_keystroke(session, events)
        events = []

        if time.time() - last_player_move >= player_move_interval:
            current_time = time.time()
            step_player(session)
            session.world.player.acc = 0
            last_player_move = current_time

        if time.time() >= last_ghost_move + ghost_move_interval:
            current_time = time.time()
            step_ghost(session)
            for ghost in session.world.ghosts:
                ghost.acc = 0
            last_ghost_move = current_time

        if time.time() >= last_render + render_interval:
            # update(session, time.time() - last_render_tick)
            current_time = time.time()
            dt = current_time - last_render
            session.world.player.acc += dt
            for ghost in session.world.ghosts:
                ghost.acc += dt
            gr.render_game(session)
            last_render = current_time

        # time.sleep(min(render_tick / 2, game_tick / 2))

        session.world.time_left = game_time - (time.time() - start_time)

# from preprocessors import MazeGenerator, MazeAdapter
from preprocessors import Parser
from engine import (GameState, build_world, handle_keystroke,
                    step_player, step_ghost, Session)
from frontend import DisplayManager
import pygame
import time

"""
Run with uv run python -m testing.playground_with_renderer
"""
"""
session = Session(world2, GameState.PLAYING, 0, 3, 1)
handle_keystroke(session, "K_DOWN")
handle_keystroke(session, "K_RIGHT")
handle_keystroke(session, "K_UP")
print("handle_kestroke(sesh, 'K_LEFT'):")
handle_keystroke(session, "K_LEFT")
print()
"""
dm = DisplayManager()
config = Parser().parse_config("config.json")

session = Session(build_world(config, 1), GameState.PLAYING)
player = session.world.player

dm.render(session, "menu", "hiscores")

game_tick = session.world.player.move_interval
ghost_tick = session.world.ghosts[0].move_interval
render_tick = game_tick/8
start_time = time.time()
last_game_tick = start_time
last_ghost_tick = start_time
last_render_tick = start_time
game_time = session.world.time_left

while session.world.time_left >= 0:

    if time.time() >= last_game_tick + game_tick:
        events = pygame.event.get()
        handle_keystroke(session, events)
        step_player(session)
        session.world.player.acc = 0
        if time.time() >= last_ghost_tick + ghost_tick:
            step_ghost(session)
            for ghost in session.world.ghosts:
                ghost.acc = 0
            last_ghost_tick += ghost_tick
        last_game_tick += game_tick

    if time.time() >= last_render_tick + render_tick:
        # update(session, time.time() - last_render_tick)
        session.world.player.acc += render_tick
        for ghost in session.world.ghosts:
            ghost.acc += render_tick
        dm.render(session, "menu", "hiscores")
        last_render_tick += render_tick

    time.sleep(min(render_tick / 2, game_tick / 2))

    session.world.time_left = game_time - (time.time() - start_time)

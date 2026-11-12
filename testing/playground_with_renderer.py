# from preprocessors import MazeGenerator, MazeAdapter
from engine import GameState, build_world, handle_keystroke, Session, update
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

session = Session(build_world((16, 12), 42), GameState.PLAYING)
player = session.world.player

dm.render(session, "menu", "hiscores")

game_tick = 1/6
render_tick = 1/24
start_time = time.time()
last_game_tick = start_time
last_render_tick = start_time

while True:

    if time.time() >= last_game_tick + game_tick:
        events = pygame.event.get()
        handle_keystroke(session, events)
        update(session, 0.25)
        last_game_tick += game_tick

    if time.time() >= last_render_tick + render_tick:
        dm.render(session, "menu", "hiscores")
        last_render_tick += render_tick

    time.sleep(min(render_tick / 2, game_tick / 2))

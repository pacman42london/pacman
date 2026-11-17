# from preprocessors import MazeGenerator, MazeAdapter
"""
from preprocessors import Parser
from controller import GameState, Session, DisplayManager
from game import build_world, handle_keystroke, step_player, step_ghost
import pygame
import time
from main_menu import MenuRenderer
from game import GameRenderer
from highscores import HighscoresRenderer
"""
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
"""
screen_w, screen_h = 1280, 720
screen = pygame.display.set_mode((screen_w, screen_h))
dm = DisplayManager((1280, 720),
                    MenuRenderer(),
                    GameRenderer(screen,
                                 (screen_w, screen_h)),
                    HighscoresRenderer()
                    )
config = Parser().parse_config("config.json")

session = Session(build_world(config, 1), GameState.PLAYING)
player = session.world.player

dm.render(session, "menu", "hiscores")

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
        dm.render(session, "menu", "hiscores")
        last_render = current_time

    # time.sleep(min(render_tick / 2, game_tick / 2))

    session.world.time_left = game_time - (time.time() - start_time)
"""

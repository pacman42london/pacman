from preprocessors import Parser
from game import (GameState, build_world, handle_keystroke,
                  step_player, step_ghost, Session, GameRenderer)
from shared_utils import ProgramState
import pygame
import time


class GameController:
    """
    Responsible for running the game when in PromgramState.GAME
    Includes countdown, multiple levels, pause menu feature
    Game over/ win/ quit at end leads to ProgramState.HighScores
    or ProgramState.MainMenu
    """
    def __init__(self, config_file: str,
                 screen: pygame.Surface,
                 screen_dimensions: tuple[int, int]) -> None:
        self.config = Parser().parse_config(config_file)
        self.session = Session(build_world(self.config, 1),
                               GameState.PLAYING)

        gr = GameRenderer(screen, screen_dimensions)
        gr.setup_maze(self.session.world)
        gr.render_game(self.session)
        self.gr = gr

    def game_loop(self) -> ProgramState:

        gr = self.gr
        session = self.session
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
            # handle game inputs or pause
            handle_keystroke(session, events)
            events = []

            if session.state == GameState.MENU:
                # if pause menu, change session.state,
                # pause with options to resume/quit
                break

            elif session.state == GameState.QUIT:
                return ProgramState.QUIT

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

        session.state = GameState.GAME_OVER
        return ProgramState.QUIT  # if run out of time, highscores option?

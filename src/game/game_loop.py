from .game_engine import handle_keystroke, step_player, step_ghost, update
from .game_renderer import GameRenderer
from .state import Session, GameState
import pygame
import time


class GameLoop:
    def __init__(self, session: Session, renderer: GameRenderer):
        self.session = session
        self.gr = renderer

    def run(self) -> GameState:
        session = self.session
        clock = pygame.time.Clock()
        while session.state == GameState.PLAYING:
            dt = clock.tick(60) / 1000
            handle_keystroke(session, pygame.event.get())
            update(session, dt)
            self.gr.render_game(session)
        return session.state
        """
        session = self.session
        world = session.world
        p_interval = world.player.move_interval
        g_interval = world.ghosts[0].move_interval
        render_interval = p_interval / 8
        start = time.time()
        last_p_move = last_g_move = last_render = start
        game_time = world.time_left

        while session.state == GameState.PLAYING:
            handle_keystroke(session, pygame.event.get())
            now = time.time()
            if now - last_p_move >= p_interval:
                step_player(session)
                world.player.acc = 0
                last_p_move = now

            if now >= last_g_move + g_interval:
                step_ghost(session)
                for ghost in world.ghosts:
                    ghost.acc = 0
                last_g_move = now

            if now >= last_render + render_interval:
                dt = now - last_render
                world.player.acc += dt
                for ghost in world.ghosts:
                    ghost.acc += dt
                self.gr.render_game(session)
                last_render = now

            world.time_left = game_time - (time.time() - start)
            if world.time_left < 0:
                session.state = GameState.GAME_OVER
        return session.state
        """


"""
if __name__ == "__main__":
    sys.exit(GameLoop().loop())
"""

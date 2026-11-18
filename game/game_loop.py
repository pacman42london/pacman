from .game_engine import handle_keystroke, step_player, step_ghost
from .game_renderer import GameRenderer
from controller import Session, DisplayManager, GameState
import pygame
import time


class GameLoop:
    def __init__(self, dm: DisplayManager, session: Session):
        self.dm = dm
        self.dm.game = GameRenderer(dm.screen, (dm.s_width,
                                                dm.s_height))
        self.session = session
        self.player = self.session.world.player
        self.dm.render(self.session, "game")
        self.p_move_interval = self.player.move_interval
        self.g_move_interval = self.session.world.ghosts[0].move_interval
        self.render_interval = self.p_move_interval/8
        self.start_time = time.time()
        self.last_p_move = self.start_time
        self.last_g_move = self.start_time
        self.last_render = self.start_time
        self.game_time = self.session.world.time_left
        self.game_over = self.start_time + self.game_time
        self.events: list[pygame.event.Event] = []

    def loop(self) -> None:
        while (self.session.world.time_left >= 0
               and self.session.state != GameState.MENU):

            self.events += pygame.event.get()
            handle_keystroke(self.session, self.events)
            self.events = []

            if time.time() - self.last_p_move >= self.p_move_interval:
                current_time = time.time()
                step_player(self.session)
                self.session.world.player.acc = 0
                self.last_p_move = current_time

            if time.time() >= self.last_g_move + self.g_move_interval:
                current_time = time.time()
                step_ghost(self.session)
                for ghost in self.session.world.ghosts:
                    ghost.acc = 0
                self.last_g_move = current_time

            if time.time() >= self.last_render + self.render_interval:
                # update(session, time.time() - last_render_tick)
                current_time = time.time()
                dt = current_time - self.last_render
                self.session.world.player.acc += dt
                for ghost in self.session.world.ghosts:
                    ghost.acc += dt
                self.dm.render(self.session, "game")
                self.last_render = current_time

            # time.sleep(min(render_tick / 2, game_tick / 2))
            t_left = time.time() - self.start_time
            self.session.world.time_left = self.game_time - t_left


"""
if __name__ == "__main__":
    sys.exit(GameLoop().loop())
"""

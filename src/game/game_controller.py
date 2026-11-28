from preprocessors import Parser
from .game_renderer import GameRenderer
from .game_utils import GameState, Session
from .game_engine import build_world, handle_keystroke, update
from menu import MenuRenderer, MenuLoop, RESUME_MENU_OPTIONS
from shared_utils import ProgramState, DisplayOptions, ReturnScreen
import pygame


class GameController:
    """
    Responsible for running the game when in PromgramState.GAME
    Includes countdown, multiple levels, pause menu feature
    Game over/ win/ quit at end leads to ProgramState.HighScores
    or ProgramState.MainMenu
    """
    def __init__(self, config_file: str,
                 screen: pygame.Surface,
                 display_options: DisplayOptions,
                 mode: ProgramState = ProgramState.GAME) -> None:
        self.config = Parser().parse_config(config_file)
        self.num_lvl = len(self.config.levels)
        self.mode = (
                GameState.CHEAT_MODE
                if mode == ProgramState.CHEAT_MODE
                else GameState.PLAYING
                )
        self.session = Session(build_world(self.config, 1),
                               self.mode)

        self.gr = GameRenderer(screen, display_options)
        self.mr = MenuRenderer(screen, display_options)
        self.level = 1
        self.gr.setup_maze(self.session.world)
        self.m_options = RESUME_MENU_OPTIONS
        self.return_screen = ReturnScreen(screen, display_options)

    def load_level(self, level: int, state) -> None:
        self.level = level
        self.session.world = build_world(self.config, level)
        self.session.state = state
        self.gr.setup_maze(self.session.world)
        if self.session.animation_on:
            self.gr.countdown_game(self.session)

    def run(self) -> GameState:
        session = self.session
        clock = pygame.time.Clock()
        while session.state in (GameState.PLAYING,
                                GameState.CHEAT_MODE):
            dt = clock.tick(60) / 1000
            handle_keystroke(session, pygame.event.get())
            update(session, dt)
            self.gr.render_game(session)
        return session.state

    def _confirm(self, prompt) -> bool:
        answer = None
        while answer is None:
            self.return_screen.render_confirm_return(prompt)
            answer = self.return_screen.handle_keystroke_return(
                                pygame.event.get(), None, True, False)
        print("answer ", answer)
        return answer

    def game_loop(self) -> ProgramState:
        if self.session.animation_on:
            self.gr.countdown_game(self.session)
        while True:
            state = self.run()
            if state == GameState.MENU:
                state, choice = MenuLoop[GameState](self.mr,
                                                    self.m_options,
                                                    choice=0).run()
                if state == ProgramState.MAIN_MENU:
                    if self._confirm("return to the main menu?"):
                        return ProgramState.MAIN_MENU
                    continue

                    """
                    state = GameState.CONFIRM_RET_MM
                    while state == GameState.CONFIRM_RET_MM:
        <F13>                self.return_screen.render_confirm_return(
                            "return to the main menu?")
                        state = self.return_screen.handle_keystroke_return(
                                pygame.event.get(),
                                GameState.CONFIRM_RET_MM,
                                ProgramState.MAIN_MENU,
                                GameState.MENU)
                    self.session.state = state
                    continue
                    """
                if state == GameState.QUIT:
                    state = GameState.CONFIRM_QUIT
                    while state == GameState.CONFIRM_QUIT:
                        self.return_screen.render_confirm_return(
                            "quit the game?")
                        state = self.return_screen.handle_keystroke_return(
                                pygame.event.get(),
                                GameState.CONFIRM_QUIT,
                                GameState.QUIT,
                                GameState.MENU)
                    if state == GameState.QUIT:
                        return ProgramState.QUIT
                    continue
                if self.session.prev_state == GameState.CHEAT_MODE:
                    self.session.state = self.session.prev_state
                else:
                    self.session.state = GameState.PLAYING
                continue
            if state == GameState.LEVEL_COMPLETE:
                self.gr.level_complete()
                if (self.level == self.num_lvl
                        and self.session.score > 0):
                    self.gr.game_complete()
                    if self.session.prev_state == GameState.PLAYING:
                        return ProgramState.HIGH_SCORES
                    elif self.session.prev_state == GameState.CHEAT_MODE:
                        return ProgramState.MAIN_MENU
                self.load_level(self.level+1, self.session.prev_state)
                continue
            if state == GameState.GAME_OVER:
                self.gr.game_over()
                if (self.session.score > 0
                        and self.session.prev_state == GameState.PLAYING):
                    return ProgramState.HIGH_SCORES
            return ProgramState.MAIN_MENU

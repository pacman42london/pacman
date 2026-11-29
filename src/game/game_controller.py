from preprocessors import Parser
from .game_renderer import GameRenderer
from .game_utils import GameState, Session
from .game_engine import build_world, handle_keystroke, update
from menu import MenuRenderer, MenuLoop, RESUME_MENU_OPTIONS
from shared_utils import (ProgramState,
                          DisplayOptions,
                          ReturnScreen,
                          LegendRenderer)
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
        """Parse the config, build the first lvl & set up renderers.

        ARGS:
            - config_file: Path to the game config.json.
            - screen: Surface everything is drawn on.
            - display_options: Display settings shared by all renderers
            - mode: Program state the game is launched from.
            CHEAT_MODE starts the session in cheat mode, anything else
            in normal play.
        """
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
        self.lr = LegendRenderer(screen, display_options)
        self.level = 1
        self.gr.setup_maze(self.session.world)
        self.m_options = RESUME_MENU_OPTIONS
        self.return_screen = ReturnScreen(screen, display_options)

    def load_level(self, level: int, state) -> None:
        """
        Replace the current world with given level and start it.
        Rebuilds the world and the maze rendering, sets the session state,
        and plays the countdown if animations are on.

        ARGS:
            - level: Number of the level to load, starting at 1.
            - state: Game state to resume in (PLAYING or CHEAT_MODE)
        """
        self.level = level
        self.session.world = build_world(self.config, level)
        self.session.state = state
        self.gr.setup_maze(self.session.world)
        if self.session.animation_on:
            self.gr.countdown_game(self.session)

    def run(self) -> GameState:
        """
        Run the fram loop for the current level.
        Each frame handles keyboared input, then depending on the state
        eithr does nothing (paused), renders the legend, or renders the game
        and advances the simulation.

        RETURNS:
        The state that ended the loop: MENU, LEVEL_COMPLETE or GAME_OVER.
        """
        session = self.session
        clock = pygame.time.Clock()
        while session.state in (GameState.PLAYING,
                                GameState.CHEAT_MODE,
                                GameState.PAUSED,
                                GameState.LEGEND):
            dt = clock.tick(60) / 1000
            handle_keystroke(session, pygame.event.get())
            if session.state == GameState.PAUSED:
                continue
            elif session.state == GameState.LEGEND:
                self.lr.render("Legend")
            else:
                self.gr.render_game(session)
                update(session, dt)
        return session.state

    def game_loop(self) -> ProgramState:
        """
        Run the whole game, from the first countdown to the final scene.
        Repeatedly calls run() and reacts to the state it ends in.

        RETURNS:
            HIGH_SCORES if a normal game ended with the score above 0,
            QUIT if the player confirmed quitting,
            MAIN_MENU otherwise.
        """
        if self.session.animation_on:
            self.gr.countdown_game(self.session)
        while True:
            state = self.run()
            if state == GameState.MENU:
                state, choice = MenuLoop[GameState](self.mr,
                                                    self.m_options,
                                                    choice=0).run()
                if state == ProgramState.MAIN_MENU:
                    if self.return_screen.confirm_return(
                            "return to the main menu?"):
                        return ProgramState.MAIN_MENU
                    continue
                if state == GameState.QUIT:
                    if self.return_screen.confirm_return("quit the game?"):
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

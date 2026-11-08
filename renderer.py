import pygame


class DisplayManager:
    """
    Responsible for overall display management and selecting relevant renderer
    """

    def setup_renderer(self) -> None:
        self.screen_width = 1920
        self.screen_height = 1080
        self.screen = pygame.display.set_mode(
            (self.screen_width, self.screen_height))
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 16)
        self.menu = MenuRenderer()
        self.game = GameRenderer()
        self.hiscores = HiscoresRenderer()


class GameRenderer:
    """
    Responsible for rendering the game including maze and chars
    """

    def __init__(self) -> None:
        pass

    def draw_maze(self) -> None:
        pass

    def draw_pellets(self) -> None:
        pass

    def draw_ghosts(self) -> None:
        pass

    def draw_chars(self) -> None:
        pass


class MenuRenderer:
    """
    Responsible for rendering main menu, pause menu etc
    """


class HiscoresRenderer:
    """
    Responsible for rendering high scores, leaderboard etc
    """

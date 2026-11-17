import pygame
from .mm_state import Menu


WHITE = (255, 255, 255)
DARK = (100, 100, 100)

LABELS = {"start_game": "PLay", "quit_game": "Quit", "settings": "Settings"}


class MenuRenderer:
    """
    Responsible for rendering main menu, pause menu etc
    """
    def __init__(self, screen: pygame.Surface,
                 screen_dimensions: tuple[int, int],
                 menu: Menu) -> None:
        self.screen_w = screen_dimensions[0]
        self.screen_h = screen_dimensions[1]
        self.screen = screen
        self.font = pygame.font.SysFont("courier", 40)
        self.menu = menu

    def render_menu(self) -> None:
        self.screen.fill(pygame.Color("black"))
        for idx, field in enumerate(self.menu.FIELDS):
            colour = WHITE if idx == self.menu.selected else DARK
            text = self.font.render(LABELS[field], True, colour)
            self.screen.blit(text, (335, 305 + idx * 80))
        pygame.display.flip()
        # buttons: [("Play", pygame.Rect(300, 300, 140, 50)),
        #           ("Quit", pygame.Rect(300, 380, 140, 50))]
        # selected = 0
        """
        while True:
            play_text = self.font.render("Play", True, WHITE)
            quit_text = self.font.render("Quit", True, WHITE)

            self.screen.blit(play_text, (335, 305))
            self.screen.blit(quit_text, (335, 385))

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN:
                        move_through_menu(session, "K_DOWN")
                    elif event.key == pygame.K_UP:
                        move_through_menu(session, "K_UP")
                    elif event.key == pygame.K_RETURN:
                        move_through_menu(session, "K_ENTER")
            if self.menu.quit_game:
                pygame.quit()
                sys.exit()
            if self.menu.start_game:
                self.menu.start_game = False

            pygame.display.update()
        """


"""
if __name__ == "__main__":
    MenuRenderer().render_menu()
"""

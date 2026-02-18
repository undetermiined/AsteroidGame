import pygame

from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state


def main():
    try:
        pygame.init()

        print(
            f"\nStarting Asteroids with pygame version: {pygame.version.ver}\n"
            f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}\n"
        )

        screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_WIDTH))

        while True:
            log_state()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
            screen.fill("black")
            pygame.display.flip()

    except Exception as e:
        return f"Error executing Asteroid Game: {e}"


if __name__ == "__main__":
    main()

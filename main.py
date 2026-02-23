import pygame

from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state
from player import Player


def main():
    try:
        pygame.init()

        print(
            f"\nStarting Asteroids with pygame version: {pygame.version.ver}\n"
            f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}\n"
        )

        fps_clock = pygame.time.Clock()
        dt = 0
        screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

        updatable = pygame.sprite.Group()
        drawable = pygame.sprite.Group()
        Player.containers = (updatable, drawable)
        player = Player((SCREEN_WIDTH / 2), (SCREEN_HEIGHT / 2))

        while True:
            log_state()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return

            updatable.update(dt)

            screen.fill("black")

            for obj in drawable:
                obj.draw(screen)

            pygame.display.flip()

            dt = fps_clock.tick(60) / 1000

    except Exception:
        raise


if __name__ == "__main__":
    main()

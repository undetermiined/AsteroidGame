import sys

import pygame

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_event, log_state
from player import Player
from shot import Shot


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
        asteroids = pygame.sprite.Group()
        shots = pygame.sprite.Group()

        Player.containers = (updatable, drawable)
        Shot.containers = (shots, updatable, drawable)
        Asteroid.containers = (asteroids, updatable, drawable)
        AsteroidField.containers = updatable

        player = Player((SCREEN_WIDTH / 2), (SCREEN_HEIGHT / 2))
        AsteroidField()

        while True:
            log_state()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return

            updatable.update(dt)

            for ast in asteroids:
                if ast.collides_with(player):
                    log_event("player_hit")
                    print("Game over!")
                    sys.exit()

            for ast in asteroids:
                for shot in shots:
                    if ast.collides_with(shot):
                        log_event("asteroid_shot")
                        ast.split()
                        shot.kill()

            screen.fill("black")

            for obj in drawable:
                obj.draw(screen)

            pygame.display.flip()

            dt = fps_clock.tick(60) / 1000

    except Exception:
        raise


if __name__ == "__main__":
    main()

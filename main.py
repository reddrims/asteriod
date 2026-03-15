import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state

def main():
    global screen
    VERSION=pygame.version.ver
    print(f"Starting Asteroids with pygame version: {VERSION}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))


def game_loop():
    log_state()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return
    screen.fill("black")
    pygame.display.flip()


if __name__ == "__main__":
    main()
    while 1:
        game_loop()
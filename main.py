import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player

def main():
    pygame.init()
    updatable=pygame.sprite.Group()
    drawable=pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    VERSION=pygame.version.ver
    print(f"Starting Asteroids with pygame version: {VERSION}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    game_clock=pygame.time.Clock()
    dt=0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player=Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)


    #debut de la boucle
    while 1:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for drbl in drawable:
            drbl.draw(screen)
    

        #fin de la boucle
        
        pygame.display.flip()
        dt=game_clock.tick(60)/1000


if __name__ == "__main__":
    main()
import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state,log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    pygame.init()
    VERSION=pygame.version.ver
    
    #init groupes
    updatable=pygame.sprite.Group()
    drawable=pygame.sprite.Group()
    asteroids=pygame.sprite.Group()
    shots=pygame.sprite.Group()
    #init containers
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots,drawable,updatable)
    #init des instances
    asteroidField=AsteroidField()
    
    game_clock=pygame.time.Clock()
    dt=0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player=Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)

    print(f"Starting Asteroids with pygame version: {VERSION}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    #debut de la boucle
    while 1:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for aste in asteroids:
            if aste.collides_with(player):
                log_event("player_hit")
                print(f"Game over!")
                sys.exit()
                break
            for shot in shots:
                    if shot.collides_with(aste):
                        log_event("asteroid_shot")
                        shot.kill()
                        aste.split()
        for drbl in drawable:
            drbl.draw(screen)

    

        #fin de la boucle
        
        pygame.display.flip()
        dt=game_clock.tick(60)/1000


if __name__ == "__main__":
    main()
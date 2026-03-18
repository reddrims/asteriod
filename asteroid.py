import pygame
import random
from logger import  log_event
from circleshape import CircleShape
from constants import LINE_WIDTH,ASTEROID_MIN_RADIUS
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)
    def update(self, dt):
        self.position+=self.velocity*dt
    def split(self):
        self.kill()
        if self.radius<=ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        rdm=random.uniform(20,50)
        new_vector1=self.velocity.rotate(rdm)
        new_vector2=self.velocity.rotate(-rdm)
        new_radius=self.radius - ASTEROID_MIN_RADIUS
        Asteroid_child1=Asteroid(self.position.x,self.position.y,new_radius)
        Asteroid_child2=Asteroid(self.position.x,self.position.y,new_radius)
        Asteroid_child1.velocity=new_vector1*1.2
        Asteroid_child2.velocity=new_vector2*1.2

        

import pygame 
from pygame.locals import *
import time
clock=pygame.time.Clock()
pygame.init()

WIDTH=864
HEIGHT=868
fps=60

screen=pygame.display.set_mode((WIDTH,HEIGHT))
running=True 
groundspeed=3
bg=pygame.image.load(r'C:\Users\Ehsan\OneDrive\Desktop\roham coding\python game dev 2\flappy bird\images\bg1.jpeg')

class Spaceship(pygame.sprite.Sprite):
    def __init__(self,ssx,ssy):
        pygame.sprite.Sprite.__init__(self)
        self.image=pygame.image.load(f'C:\Users\Ehsan\OneDrive\Desktop\roham coding\python game dev 2\flappy bird\images\spaceship.png')
        self.rect=self.SpaceShip.get_rect()
        self.rect.centre=[ssx,ssy]
spaceship=Spaceship(50,434)

while running:
    clock.tick(fps)
    screen.blit(bg,(0,0))
    spaceship.draw()
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
    pygame.display.update()
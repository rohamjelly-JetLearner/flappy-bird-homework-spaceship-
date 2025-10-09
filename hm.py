import pygame 
from pygame.locals import *
import time
clock=pygame.time.Clock()
pygame.init()

WIDTH=864
HEIGHT=868
fps=60
gameover=False
flying=False

screen=pygame.display.set_mode((WIDTH,HEIGHT))
running=True 
groundspeed=3
bg=pygame.image.load(r'C:\Users\Ehsan\OneDrive\Desktop\roham coding\python game dev 2\flappy bird\images\bg1.jpeg')

class Spaceship(pygame.sprite.Sprite):
    def __init__(self,ssx,ssy):
        pygame.sprite.Sprite.__init__(self)
        self.image=pygame.image.load(f'C:/Users/Ehsan/OneDrive/Desktop/roham coding/python game dev 2/flappy bird/images/spaceship.png')
        self.rect=self.image.get_rect()
        self.rect.center=[ssx,ssy]
        self.vel=0
    def update(self):
        if flying == True:
            self.vel += 0.5
            if self.vel>8:
                    self.vel=8
            if self.rect.bottom<775:
                    self.rect.y += self.vel
        if gameover == False:
            if pygame.mouse.get_pressed() [0]==1 and self.click==False:
                    self.click=True
                    self.vel=-10
            if pygame.mouse.get_pressed() [0]==0:
                    self.click=False
spaceship=Spaceship(50,434)
spaceship_group=pygame.sprite.Group()
spaceship_group.add(spaceship)
while running:
    if spaceship.rect.bottom >= 850:
        gameover=True
        flying=False
    clock.tick(fps)
    screen.blit(bg,(0,0))
    spaceship_group.draw(screen)
    spaceship_group.update()
    for event in pygame.event.get():
        if event.type==pygame.MOUSEBUTTONDOWN and flying==False and gameover==False:
            flying=True
        if event.type==pygame.QUIT:
            running=False
    pygame.display.update()
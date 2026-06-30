import pygame
import random

class Bird(pygame.sprite.Sprite):
    def __init__(self,image):
        super().__init__()
        self.image=image
        self.rect=self.image.get_rect()
        self.rect.y=random.randint(-200,-50)
        self.rect.x=random.randint(50,550)
        self.mask=pygame.mask.from_surface(self.image)
        self.yspeed=2
        self.xspeed=1


    def update(self):
        self.rect.y+=self.yspeed
        
        if self.rect.y>650:
            self.kill()

import pygame

class Plane(pygame.sprite.Sprite):
    def __init__ (self,screen_rect):
        super().__init__()
        self.image=pygame.image.load('images/plane.png').convert_alpha()
        self.image=pygame.transform.smoothscale(self.image,(75,75))
        self.rect=self.image.get_rect(midbottom=screen_rect.midbottom)
        self.mask=pygame.mask.from_surface(self.image)
        self.xspeed=1
        self.yspeed=1
        self.introSpeed=2
        self.intro=False
        self.intro_target=screen_rect.centery+100


    def update(self):

        if self.intro:
            keys=pygame.key.get_pressed()
            if keys[pygame.K_LEFT] and self.rect.left>0:
                self.rect.x-=5
            if keys[pygame.K_RIGHT] and self.rect.right<600:
                self.rect.x+=5
            if keys[pygame.K_UP] and self.rect.top>300:
                self.rect.y-=5
            if keys[pygame.K_DOWN] and self.rect.bottom<600:
                self.rect.y+=5
        else:
            self.intro_move()

    def intro_move(self):
        if self.rect.y>self.intro_target:
            self.rect.y-=self.introSpeed
        else:
            self.intro=True

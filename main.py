import os
import pygame
from sys import exit
from player import Plane
from obstacle import Bird
from reward import Star
os.chdir(os.path.dirname(os.path.abspath(__file__)))


pygame.init()
screen=pygame.display.set_mode((600,600))
pygame.display.set_caption('paper plane game')
clock=pygame.time.Clock()

screen_rect=screen.get_rect()
background=pygame.image.load('images/sky.png').convert()

bird_image=pygame.image.load('images/bird.png').convert_alpha()
bird_image=pygame.transform.smoothscale(bird_image,(75,75))

star_image=pygame.image.load('images/star.png').convert_alpha()
star_image=pygame.transform.smoothscale(star_image,(50,50))

message_font=pygame.font.SysFont('curlz',50)
sub_message_font=pygame.font.SysFont('curlz',30)
score_font=pygame.font.SysFont('curlz',40)

obstacles_timer=pygame.USEREVENT +1
star_timer=pygame.USEREVENT+2

def reset_game():
    global plane, plane_group, bird_group, star_group, score, game_over

    plane=Plane(screen_rect)
    plane_group=pygame.sprite.GroupSingle(plane)

    bird_group=pygame.sprite.Group()
    star_group=pygame.sprite.Group()

    score=0
    game_over=False

    pygame.time.set_timer(obstacles_timer,2000)
    pygame.time.set_timer(star_timer,5000)

reset_game()

game_over_text= message_font.render('GAME OVER', True, 'black')
game_over_rect=game_over_text.get_rect(center=(300,250))
         
restart_text=sub_message_font.render('Press R to Restart or ESC to Quit', True, 'black')
restart_rect=restart_text.get_rect(center=(300,350))

running=True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running =False
            pygame.quit()
            exit()

        if not game_over:
            if event.type == obstacles_timer :
                if len(bird_group)<10:
                    bird_group.add(Bird(bird_image))
            if event.type==star_timer:
                star_group.add(Star(star_image))

        if game_over and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            if event.key == pygame.K_r:
                reset_game()
            
           
    screen.blit(background,(0,0))


    if not game_over:
        plane_group.update()
        plane_group.draw(screen)

    
        if plane.intro:
            bird_group.update()
            bird_group.draw(screen)
            star_group.update()
            star_group.draw(screen)

        if pygame.sprite.spritecollide(plane, bird_group, False,pygame.sprite.collide_mask):
            game_over=True
    
        if pygame.sprite.spritecollide(plane, star_group, True,pygame.sprite.collide_mask):
            score+=5

            new_delay=max(500,2000-(score*30))
            pygame.time.set_timer(obstacles_timer,new_delay)
            

    score_text=score_font.render(f'Score : {score}',True,'Black')
    screen.blit(score_text,(10,10))

    if game_over:
        screen.blit(game_over_text,game_over_rect)
        screen.blit(restart_text,restart_rect)

    pygame.display.update()
    clock.tick(60)

pygame.quit()
exit()

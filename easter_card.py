import pygame
import time

pygame.init()
WIDTH = 500
HEIGHT = 500
screen = pygame.display.set_mode((WIDTH,HEIGHT))

pygame.display.set_caption("Easter Card")
image = pygame.image.load("Pro_Game_Dev/easter_card_animation/bunny.png")
image = pygame.transform.scale(image,(WIDTH,HEIGHT))



run = True

while run:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            run = False
    screen.blit(image,(0,0))
    pygame.display.update()
    time.sleep(3)

    image1 = pygame.image.load("Pro_Game_Dev/easter_card_animation/egg.png")
    image1 = pygame.transform.scale(image1,(WIDTH,HEIGHT))
    screen.blit(image1,(0,0))
    
    pygame.display.update()
    time.sleep(3)


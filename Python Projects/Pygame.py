import pygame
pygame.init()

pygame.display.set_mode((600, 400))

State = True
while State:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            State = False
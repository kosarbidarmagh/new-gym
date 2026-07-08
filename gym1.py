
import pygame
import random 
pygame.init()

screen= pygame.display.set_mode((800,600))
clock = pygame.time.Clock()
run=True

x=400
y=300

size=10

r2x=400
r2y=400

r1size=30
while run:

    screen.fill((0,0,0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run=False

    r1=pygame.Rect(x,y,r1size,r1size)

    r2=pygame.Rect(r2x,r2y,30,30)

    pos = pygame.mouse.get_pos()

    r1.center=pos
    
    
    pygame.draw.rect(screen,(0,255,255),r2)

    r1size=r1size-1

    if r1.colliderect(r2):
        pygame.draw.rect(screen,(255,0,0),r1)
        r2x= random.randint(50,700)
        r2y= random.randint(50,500)

        r1size=r1size+30
    else:
        pygame.draw.rect(screen,(0,255,0),r1)
    
    key= pygame.key.get_pressed()

    if key[pygame.K_w]:
        y=y-10
    
    if key[pygame.K_a]:
        x=x-10
    
    if key[pygame.K_s]:
        y=y+10
    
    if key[pygame.K_d]:
        x=x+10
    

 

    if x>800:
        x=0


    pygame.display.flip()

    clock.tick(30)

pygame.quit()
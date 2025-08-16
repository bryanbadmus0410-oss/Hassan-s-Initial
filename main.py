import pygame

pygame.init()

screen = pygame.display.set_mode((800,600))

pygame.display.set_caption("Hassan's Initial")

x = 300
y = 200
size = 20 
position = (x,y,size,size)
for i in range(200):
    position = (x,y,size,size)
    pygame.draw.rect(screen,"blue", position)
    y += 1
    pygame.display.flip()

x = 300
y = 300
for i in range(100):
    position = (x,y,size,size)
    pygame.draw.rect(screen,"blue", position)
    x += 1
    pygame.display.flip()
    
x = 400
y = 200  
for i in range(200):

    position = (x,y,size,size)
    pygame.draw.rect(screen,"blue", position)
    y += 1
    pygame.display.flip()


gameloop = True
while gameloop:
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        gameloop = False
pygame.quit()
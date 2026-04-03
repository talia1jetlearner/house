import pygame


WIDTH= 600
HEIGHT=600

screen= pygame.display.set_mode((WIDTH,HEIGHT))

screen.fill("light blue")

while True:
        
    for event in pygame.event.get():
        if event.type== pygame.QUIT:
            pygame.quit()

        pygame.draw.rect(screen,"green",(0,500,600,200)) 
        pygame.draw.circle(screen,"yellow",(50,50),40)    
        pygame.draw.rect(screen,"orange",(100,200,400,300))
        pygame.draw.rect(screen,"orange",(150,70,50,100))    
        pygame.draw.polygon(screen,"brown",[(550,200),(50,200),(295,50)])
        pygame.draw.rect(screen,"light blue",(340,270,100,100))  
        pygame.draw.rect(screen,"brown",(150,300,100,200))      
        

    pygame.display.update()
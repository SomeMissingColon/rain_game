import pygame
import random
import sys

pygame.init()
font = pygame.font.SysFont('Times New Roman', 15)
pygame.font.init()
screen =  pygame.display.set_mode((600,600))
clock = pygame.time.Clock()
#clock.tick(30)
running = True



class Drop:
    def __init__(self):
        w ,h = pygame.display.get_surface().get_size()
        self.x = random.randint(0,w)    
        self.y = random.randint(-30,-5)  
        
        self.velocity = 1
        self.color = (random.randint(30,200),random.randint(30,200),random.randint(30,200))        
        self.active = True                   
    def _update(self):
    
        self.velocity += 0.0098
        self.y += self.velocity

        w ,h = pygame.display.get_surface().get_size()

        self.rect = pygame.Rect(self.x,self.y,4,6)
        for material in materials:
            
            if pygame.Rect.colliderect(self.rect,material.rect):
               self.active = False
           
        if self.y > h:
            del self
    
    def draw(self):
        self._update()
        pygame.draw.rect(screen,self.color,(self.x,self.y,4,6))

class Material:
    def __init__(self,mouse_pos):
        self.pos = mouse_pos
      
        self.rect = pygame.Rect(self.pos[0],self.pos[1],5,5)
    def draw(self):
        pygame.draw.circle(screen,(0,0,0),(self.pos),5)        
        self.rect = pygame.Rect(self.pos[0],self.pos[1],5,5)
class Brother: 
    def __init__(self):

        w ,h = pygame.display.get_surface().get_size()
        
        self.pos = (random.randint(0+50,w-50),h-50)
        self.rect = pygame.Rect(self.pos[0],self.pos[1],30,30)
    def draw(self):
        pygame.draw.circle(screen,(250,250,250),(self.pos),30)        

bro = Brother()
        
        
droplets =[]        
materials =[]
while running:
    screen.fill((0,0,50))
    droplets.append(Drop())
    for event in pygame.event.get():
        if event.type == pygame.QUIT: sys.exit()
    
    if pygame.mouse.get_pressed()[0]:
        materials.append(Material(pygame.mouse.get_pos()))
    for drop in droplets:
        if drop.active:
            drop.draw() 
    for material in materials:
        material.draw()
    bro.draw()
    pygame.display.flip()
import pygame
import random

pygame.init()

### Edit this variable ###
name = 'Your Mother'


### Do not edit below this line ###
''' Constants and Settings '''
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
TITLE = 'Demo Animation'
FPS = 60

BLACK = (0, 0, 0)
VIOLET = (148, 0, 211)
INDIGO = (75, 0, 130)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)	
ORANGE = (255, 127, 0)
RED = (255, 0 , 0)
ROYGBIV = [RED, ORANGE, YELLOW, GREEN, BLUE, INDIGO, VIOLET]

MY_FONT = pygame.font.Font(None, 64)

SPEED = 3


''' Make a window '''
window = pygame.display.set_mode([SCREEN_WIDTH, SCREEN_HEIGHT])
pygame.display.set_caption(TITLE)
clock = pygame.time.Clock()


''' helper functions '''
def render_text():
    global text, rect

    color = random.choice(ROYGBIV)
    text = MY_FONT.render(name, True, color)
    rect = text.get_rect()

def set_color():
    global text, rect
    
    color = random.choice(ROYGBIV)
    center = rect.center
    text = MY_FONT.render(name, True, color)
    rect.center = center
    
def set_starting_location():
    global rect
    
    rect.x = random.randint(0, SCREEN_WIDTH - rect.width)
    rect.y = random.randint(0, SCREEN_HEIGHT - rect.height)

def set_starting_speed():
    global vx, vy
    
    r1 = random.randint(0, 1)
    r2 = random.randint(0, 1)
    
    if r1 == 0:
        vx = -1 * SPEED
    else:
        vx = SPEED

    if r2 == 0:
        vy = -1 * SPEED
    else:
        vy = SPEED


''' Setup '''
render_text()
set_starting_location()
set_starting_speed()


''' Game loop '''
running = True

while running:
    ''' event handling '''
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    ''' logic '''
    rect.x += vx
    rect.y += vy

    if rect.left <= 0 or rect.right >= SCREEN_WIDTH:
        vx *= -1
        set_color()
        
    if rect.top <= 0 or rect.bottom >= SCREEN_HEIGHT:
        vy *= -1
        set_color()

    ''' drawing '''
    window.fill(BLACK)
    window.blit(text, rect)
    
    pygame.display.update()
    clock.tick(FPS)
    
pygame.quit()

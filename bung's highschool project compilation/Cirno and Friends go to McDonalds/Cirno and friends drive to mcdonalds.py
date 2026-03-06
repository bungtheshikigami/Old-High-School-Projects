# Imports
import pygame
import random
import math



# Initialize game engine
pygame.init()


# Window settings
WIDTH = 1366
HEIGHT = 768
SIZE = (WIDTH, HEIGHT)
TITLE = "Cirno and Friends"
REFRESH_RATE = 60


# Define colors
GREEN = (0, 150, 0)
DARK_GREEN = (50, 100, 60)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 200)
SKY_REGULAR = (66, 202, 255)
ASPHALT = (16.5, 16.1, 13.3)
cloud_colour = (255, 255, 255)
sun_colour = YELLOW
BROWN = (110, 60, 60)

# Animation states
REGULAR = 0
WINTER = 1
CHERRY = 2
DESERT = 3



# Image loading
player = pygame.image.load("animations/Reimu_car_Reimu_Car2.png")  #player as car

cutscene = pygame.image.load("animations/mcdonalds_1.png")
cutscene2 =  pygame.image.load("animations/mcdonalds_2_return_of_the_borgar.png")
cutscene3 =  pygame.image.load("animations/mcdonalds_table.png")



# Make the window
window = pygame.display.set_mode(SIZE)
pygame.display.set_caption(TITLE)
clock = pygame.time.Clock()


# Cloud settings
clouds = []

for n in range(20):
    x = random.randrange(0, 1600)
    y = random.randrange(0, 100)
    c = [x, y]
    clouds.append(c)


# Snow settings

##snow = []
##
##for n in range(100):
##  x = random.randrange(0, WIDTH)
##  y = random.randrange(-50, 60)
##  d = random.randrange(1, 3)
##  s = [x, y, d]
##  snow.append(s)


# Draw functions
    
    

        
        
    
    

def draw_sun(x, y):
    pygame.draw.ellipse(window, sun_colour, [x, y, 125, 125])

    
def draw_cloud(x, y):
    pygame.draw.ellipse(window, cloud_colour, [x, y + 20, 40 , 40])
    pygame.draw.ellipse(window, cloud_colour, [x + 60, y + 20, 40 , 40])
    pygame.draw.ellipse(window, cloud_colour, [x + 20, y + 10, 25, 25])
    pygame.draw.ellipse(window, cloud_colour, [x + 35, y, 50, 50])
    pygame.draw.rect(window, cloud_colour, [x + 20, y + 20, 60, 40])
    
    
def draw_ground(x,y):
    pygame.draw.rect(window, GREEN, [x, y, WIDTH, 800])
    


def draw_road(y):
    pygame.draw.rect(window, ASPHALT, [0, 450, WIDTH, 250])
    
    for x in range(5, WIDTH, 200):
        pygame.draw.rect(window, WHITE, [x, 570, 50, 5])
        
    
    
def draw_snow():
    for s in snow:
        x = s[0]
        y = s[1]
        d = s[2]

        pygame.draw.ellipse(window, WHITE, [x, y, d, d])
        

def draw_fence(y):
    

    for x in range(5, WIDTH, 20):
        pygame.draw.polygon(window, WHITE, [[x+5, y], [x+10, y+5], [x+10, y+40], [x, y+40], [x, y+5]])


def draw_trees(y):

    for x in range(-20, WIDTH, 300):
        
        pygame.draw.rect(window, BROWN, [x + 50, y + 120, 40, 40])
        pygame.draw.polygon(window, DARK_GREEN, [[x, y + 120], [x + 140, y + 120], [x + 70, y]])

def draw_mountains(y):

    for x in range(-40, WIDTH, 60):
        pygame.draw.polygon(window, BROWN, [[x, y + 160], [x + 140, y + 160], [x + 70, y]])

        
# Initalization State

biome = REGULAR
player_x = 0 #X Postion of the Player when initialized
player_y = 100 #Y Position of the Player when initialized



#pygame.mixer.music.load("sounds/music.wav") ''' BGM of the game '''
#pygame.mixer.sound.load("sounds/car.wav") ''' The constant vroom of the car '''
#pygame.mixer.music.load("sounds/windrush.wav") ''' The breeze before the storm '''
#pygame.mixer.music.load("sounds/suika_theme.wav") ''' Arrival at mcdonalds '''
#pygame.mixer


# Game loop
running = True
ticks = 0

while running:
    #Inputs and settings
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

            ''' DEBUGGING KEYS '''
            #if event.key  == pygame.K_c:
              # biome = [1, 4]
            

    
    # Movement for player, UNIVERSAL VALUE
    pressed = pygame.key.get_pressed()

    if pressed[pygame.K_w]:
        player_y -= 2
    elif pressed[pygame.K_s]:
        player_y += 2
        
    if pressed[pygame.K_a]:
        player_x -= 2
    elif pressed[pygame.K_d]:
        player_x += 2


    



    # Cloud Position

    for c in clouds:
        c[0] -= 1

        if c[0]  < -100:
           c[0] = random.randrange(1366, 3366) # Generation of clouds from the right
           c[1] = random.randrange(0, 150)

    if player_y > 160:
        player_y = 160

    elif player_y < -65:
        player_y = -65

    elif player_x > 1366:
        player_x > 1366

    # 60 ticks = 1 second

    ticks += 1

    if ticks > 60 * 1000:
        mcdonalds()

    # Conditions of the enviornment

    
    
    if biome == REGULAR:
        ''' Regular '''
        window.fill(SKY_REGULAR)

        draw_sun(1100, 10)

        draw_mountains(210)

        for c in clouds:
             draw_cloud(c[0], c[1])

        draw_ground(0, 350)
    
        draw_road(450)
        
        draw_fence(309)

        draw_trees(250)

        window.blit(player, [player_x, player_y])

    
    
    elif biome == 2:
        ''' Winter '''
        window.fill(SKY_REGULAR)

        draw_sun(1100, 10)

        draw_ground(0, 350)

        draw_road(0, 450)

        draw_fence(309)

    
    
    elif biome == 3:
        ''' Cherry Blossom '''
        window.fill(SKY_REGULAR)

        draw_sun(1100, 10)

        draw_ground(0, 350)

        draw_road(0, 450)

        draw_fence(309)

   
    '''
    else:
         window.fill(SKY_REGULAR)

        draw_sun(1100, 10)

        draw_ground(0, 350)

        draw_road(450)

        draw_fence(309)


        for c in clouds:
            draw_cloud(c[0], c[1])

            #load car thingy here soon
    '''
        
        

    # Driving through snow
    
    #elif fuyu:



     # Update screen
    pygame.display.update()
    clock.tick(REFRESH_RATE)


        # Close window on quit
pygame.quit()

            

        
        
        



# Imports
import pygame
import math




# Settings
GRID_SIZE = 64
WIDTH = 25 * GRID_SIZE  # 1600
HEIGHT = 16 * GRID_SIZE # 960
TITLE = "Shooty game"
FPS = 60


BLACK = (0, 0, 0)
DARK_GRAY = (100, 100, 100)
LIGHT_GRAY = (200, 200, 200)
WHITE = (255, 255, 255)
WATER = (22, 187, 224)
TILE = (219, 219, 219)

TITLE_FONT = 'fonts/kenvector_future.ttf'
DEFAULT_FONT = None
FONT_SIZE_SM = 32
FONT_SIZE_MD = 48
FONT_SIZE_LG = 64
FONT_SIZE_TITLE = 96

P1_LOC = [2, 6]
P1_IMG = 'images/man_gun.png'
P1_CONTROLS = { 'up': pygame.K_w,
                'down': pygame.K_s,
                'left': pygame.K_a,
                'right': pygame.K_d,
                'shoot': pygame.K_SPACE,
                'slow': pygame.K_LSHIFT}

P2_LOC = [22, 6]
P2_IMG = 'images/woman_gun.png'
P2_CONTROLS = { 'up': pygame.K_UP,
                'down': pygame.K_DOWN,
                'left': pygame.K_LEFT,
                'right': pygame.K_RIGHT,
                'shoot': pygame.K_RCTRL,
                'slow': pygame.K_x}

PLAYER_SPEED = 5
PLAYER_HEALTH = 5
PLAYER_MAX_HEALTH = 5

WALL_IMG = 'images/block.png'
WALL_LOCS = [[3, 5], [3, 6], [3, 7], [1, 10], [1, 2],  # P1 spawn
             [21, 5], [21, 6], [21, 7], [23, 2], [23, 10], # P2 spawn
             [7, 3], [7, 9], [17, 3], [17, 9], [12, 6],  # Main Square area
             [5, 11], [6, 11], [7, 11], [8, 11], [9, 11], [10, 11], [11, 11], [12, 11], [13, 11], [14, 11], [15, 11], [16, 11], [17, 11], [18, 11], [19, 11], # Hallway below
             [5, 12], [19, 14], [12, 13]] 

GEM_IMG = 'images/gem.png'
GEM_SND = 'sounds/gem.ogg'
GEM_VALUE = 1
GEM_LOCS = [[1, 6], [4, 6],  # P1 Area
            [23, 6], [20, 6],  # P2 Area
            [11, 5], [11, 6], [11, 7], [12, 7,], [13, 7], [13, 6], [13, 5], [12, 5], [12, 3], [12, 9],  # Around Plaza
            [6, 12], [18, 14]]

WATER_LOCS = [[0, 1], [0, 2], [0, 3], [0, 4], [0, 5], [0, 6], [0, 7], [0, 8], [0, 9], [0, 10], [0, 11], [0, 12], [0, 13], [0, 14],  # Left to Down
              [1, 0], [2, 0], [3, 0], [4, 0], [5, 0], [6, 0], [7, 0], [8, 0], [9, 0], [10, 0], [11, 0], [12, 0], [13, 0], [14, 0], [15, 0], [16, 0], [17, 0], [18, 0], [19, 0], [20, 0], [21, 0], [22, 0], [23, 0], # Top Left to Right
              [1, 15], [2, 15], [3, 15], [4, 15], [5, 15], [6, 15], [7, 15], [8, 15], [9, 15], [10, 15], [11, 15], [12, 15], [13, 15], [14, 15], [15, 15], [16, 15], [17, 15], [18, 15], [19, 15], [20, 15], [21, 15], [22, 15], [23, 15], # Bottom Left to Right
              [24, 1], [24, 2], [24, 3], [24, 3], [24, 4], [24, 5], [24, 6], [24, 7 ], [24, 8], [24, 9], [24, 10], [24, 11], [24, 12], [24, 13], [24, 14],   #Bottom Right to Top 
              [3, 5], [3, 6], [3, 7], [1, 10], [1, 2],  # P1 spawn
              [21, 5], [21, 6], [21, 7], [23, 2], [23, 10], # P2 spawn
              [7, 3], [7, 9], [17, 3], [17, 9],  # Main Square area
              [5, 11], [6, 11], [7, 11], [8, 11], [9, 11], [10, 11], [11, 11], [12, 11], [13, 11], [14, 11], [15, 11], [16, 11], [17, 11], [18, 11], [19, 11], # Hallway below
              [5, 12], [19, 14], [12, 13]]
               

SHOTGUN_IMG = 'images/Power.png'
SHOTGUN_LOCS = [[1, 1], [1, 14], # Left Side
                [23, 1], [23, 14]] # Right Side

ROCKET_IMG = 'images/F_Power.png'
RLBULLET_IMG = 'images/bullet_RL.png'
RLBULLET2_IMG = 'images/bullet_RL2.png'
ROCKET_LOCS = [[1, 30]]

HP_IMG = 'images/hp.png'
HP_LOCS = [[12, 6]]


BULLET_IMG = 'images/bullet_reg.png'
BULLET2_IMG = 'images/bullet_reg_2.png'
BULLET_SPEED = 5


START = 1
PLAYING = 2
END = 3
INSTRUCTIONS = 4
PAUSE = 5

INSTRU_IMG = 'images/instructions.png'





# Start pygame
pygame.init()
window = pygame.display.set_mode([WIDTH, HEIGHT])
pygame.display.set_caption(TITLE)
clock = pygame.time.Clock()


# Load assets
''' fonts '''
font_sm = pygame.font.Font(DEFAULT_FONT, FONT_SIZE_SM)
font_md = pygame.font.Font(DEFAULT_FONT, FONT_SIZE_MD)
font_lg = pygame.font.Font(DEFAULT_FONT, FONT_SIZE_LG)
font_title = pygame.font.Font(TITLE_FONT, FONT_SIZE_TITLE)

''' images '''
p1_rt = pygame.image.load(P1_IMG).convert_alpha()
p1_up = pygame.transform.rotate(p1_rt, 90)
p1_lt = pygame.transform.rotate(p1_rt, 180)
p1_dn = pygame.transform.rotate(p1_rt, 270)
p1_images = [p1_up, p1_rt, p1_dn, p1_lt]
        
p2_rt = pygame.image.load(P2_IMG).convert_alpha()
p2_up = pygame.transform.rotate(p2_rt, 90)
p2_lt = pygame.transform.rotate(p2_rt, 180)
p2_dn = pygame.transform.rotate(p2_rt, 270)
p2_images = [p2_up, p2_rt, p2_dn, p2_lt]

wall_img = pygame.image.load(WALL_IMG).convert_alpha()
gem_img = pygame.image.load(GEM_IMG).convert_alpha()
bullet_img = pygame.image.load(BULLET_IMG).convert_alpha()
shotgun_img = pygame.image.load(SHOTGUN_IMG).convert_alpha()
rocket_img = pygame.image.load(ROCKET_IMG).convert_alpha()
rocket_shot_img = pygame.image.load(RLBULLET_IMG).convert_alpha()
instructions_img = pygame.image.load(INSTRU_IMG)
hp_img = pygame.image.load(HP_IMG).convert_alpha()

''' sounds '''
HIT_SND = 'sounds/se_damage00.wav'
DEAD_SND = 'sounds/se_pldead00.wav'
ALERT_SND = 'sounds/se_alert.wav'
SHOTGUN_SND = 'sounds/se_tan01.wav'
POWER_SND = 'sounds/se_powerup.wav'
FPOWER_SND = 'sounds/se_cardget.wav'
RFIRE_SND = 'sounds/rocket_fire.wav'
REX_SND = 'sounds/rocket_explode.wav'
HEALTHUP_SND = 'sounds/se_powerup.wav'


gem_snd = pygame.mixer.Sound(GEM_SND)
hit_snd = pygame.mixer.Sound(HIT_SND)
dead_snd = pygame.mixer.Sound(DEAD_SND)
alert_snd = pygame.mixer.Sound(ALERT_SND)
shotgun_snd = pygame.mixer.Sound(SHOTGUN_SND)
shotpick_snd = pygame.mixer.Sound(POWER_SND)
rocketpick_snd = pygame.mixer.Sound(FPOWER_SND)
rocketfire_snd = pygame.mixer.Sound(RFIRE_SND)
rockethit_snd = pygame.mixer.Sound(REX_SND)
hp_get_snd = pygame.mixer.Sound(HEALTHUP_SND)

# Sprite classes
class Character(pygame.sprite.Sprite):
    def __init__(self, images, x, y, controls):
        super().__init__()

        self.images = images
        self.direction = 0
        self.image = self.images[self.direction]
        self.rect = self.image.get_rect()
        
        self.rect.centerx = x
        self.rect.centery = y
        self.vx = 0
        self.vy = 0
        
        self.score = 0
        self.speed = PLAYER_SPEED
        self.health = PLAYER_HEALTH
        self.max_health = PLAYER_MAX_HEALTH
        self.shot_speed = BULLET_SPEED

        self.controls = controls
        self.guntype = "normal"
        
        
    def move(self):
        self.rect.x += self.vx
        hits = pygame.sprite.spritecollide(self, obstacles, False)

        for wall in hits:
            if self.rect.centerx < wall.rect.centerx:
                self.rect.right = wall.rect.left
            else:
                self.rect.left = wall.rect.right

        self.rect.y += self.vy
        hits = pygame.sprite.spritecollide(self, obstacles, False)

        for wall in hits:
            if self.rect.centery < wall.rect.centery:
                self.rect.bottom = wall.rect.top
            else:
                self.rect.top = wall.rect.bottom

    def normal_shot(self):
        global TOTAL_SHOTS
        
        speed = BULLET_SPEED + self.score
        ''' position the bullet at the end of the gun '''

        if self.direction == 0:
            x = self.rect.centerx + 6
            y = self.rect.top - 24

            vx1 = 0
            vy1 = -speed
             
        elif self.direction == 1:
            x = self.rect.right
            y = self.rect.centery + 6

            vx1 = speed
            vy1 = 0
            
        elif self.direction == 2:
            x = self.rect.centerx - 13
            y = self.rect.bottom

            vx1 = 0
            vy1 = speed
            
        elif self.direction == 3:
            x = self.rect.left - 16
            y = self.rect.centery - 16

            vx1 = -speed
            vy1 = 0

        ''' make sure the player doesn't get hit by it's own bullets when moving '''

        x += self.vx
        y += self.vy
        
        b = Bullet(bullet_img, x, y, vx1, vy1)
        bullets.add(b)

        TOTAL_SHOTS += 1
        shotgun_snd.play()
        print("Pew!")

    def shotgun(self):
        global TOTAL_SHOTS
        speed = BULLET_SPEED + self.score

        if self.direction == 0:
             x = self.rect.centerx -6
             y = self.rect.top - 25

             x2 = self.rect.centerx 
             y2 = self.rect.top - 25

             x3 = self.rect.centerx + 6
             y3 = self.rect.top - 25

             vx1 = -1 
             vx2 = 0 
             vx3 = 1 
             vy1 = -speed
             vy2 = -speed
             vy3 = -speed
                
        elif self.direction == 1:
             x = self.rect.right + 20
             y = self.rect.centery 
            
             x2 = self.rect.right + 20
             y2 = self.rect.centery 

             x3 = self.rect.right + 20
             y3 = self.rect.centery

             vx1 = speed
             vx2 = speed
             vx3 = speed
             vy1 = -1
             vy2 = 0
             vy3 = 1
            
        elif self.direction == 2:
             x = self.rect.centerx - 13
             y = self.rect.bottom + 20
            
             x2 = self.rect.centerx - 13
             y2 = self.rect.bottom + 20

             x3 = self.rect.centerx - 13
             y3 = self.rect.bottom + 20

             vx1 = -1
             vx2 = 0
             vx3 = 1
             vy1 = speed
             vy2 = speed
             vy3 = speed
             
        elif self.direction == 3:
             x = self.rect.left - 20
             y = self.rect.centery - 7.5
             
             x2 = self.rect.left - 20
             y2 = self.rect.centery - 13

             x3 = self.rect.left - 20
             y3 = self.rect.centery - 20

             x += self.vx
             y += self.vy

             vx1 = -speed
             vx2 = -speed
             vx3 = -speed
             vy1 = -1
             vy2 = 0
             vy3 = 1


        b1 = Bullet(bullet_img, x, y, vx1, vy1)
        b2 = Bullet(bullet_img, x, y, vx2, vy2)
        b3 = Bullet(bullet_img, x, y, vx3, vy3)
        bullets.add(b1, b2, b3)
        
        TOTAL_SHOTS += 1
        shotgun_snd.play()
        print("Pew!")


    def rocket_shot(self):
        speed = BULLET_SPEED + self.score
        ''' position the bullet at the end of the gun '''

        if self.direction == 0:
            x = self.rect.centerx + 6
            y = self.rect.top - 24

            vx1 = 0
            vy1 = -speed
         
        elif self.direction == 1:
            x = self.rect.right
            y = self.rect.centery + 6

            vx1 = speed
            vy1 = 0
        
        elif self.direction == 2:
            x = self.rect.centerx - 13
            y = self.rect.bottom

            vx1 = 0

            vy1 = speed
            
        elif self.direction == 3:
            x = self.rect.left - 16
            y = self.rect.centery - 16

            vx1 = -speed
            vy1 = 0

            ''' make sure the player doesn't get hit by it's own bullets when moving '''

        x += self.vx
        y += self.vy

        r = Bullet(rocket_shot_img, x, y, vx1, vy1)
        bullets.add(r)

        rocketfire_snd.play()
        print("Kung Pow Boom!")
        

    def shoot(self):
        if self.guntype == "shotgun":
            self.shotgun()
            self.guntype = "normal_shot"
         
        elif self.guntype == "rocket":
            self.rocket_shot()
            self.guntype = "normal_shot"
            

        else:
            self.normal_shot()
        
    def check_edges(self):
        if self.rect.top < 0:
            self.rect.top = 0
        elif self.rect.bottom > HEIGHT:
            self.rect.bottom = HEIGHT
        
        if self.rect.left < 0:
            self.rect.left = 0
        elif self.rect.right > WIDTH:
            self.rect.right = WIDTH

    def check_items(self):
        hits = pygame.sprite.spritecollide(self, items, False)

        for item in hits:
            item.apply(self)

    def check_bullets(self):
        hits = pygame.sprite.spritecollide(self, bullets, True)

        for bullet in hits:
            self.health -= 1
            hit_snd.play()
            print('Oof')
            

    def die(self):
        print("Aaaaaarrrrrgggg!!!")
        self.kill()
        dead_snd.play()
        
    def check_status(self):
        if self.health <= 0:
            self.die()
            
    def set_image(self):
        center = self.rect.center
        self.image = self.images[self.direction]
        self.rect = self.image.get_rect()
        self.rect.center = center

    def process_input(self, keys_pressed, keydown_events):
        self.vx = 0
        self.vy = 0
        speed_mod = 1

        if keys_pressed[ self.controls ['slow'] ]:
            speed_mod = 0.25
            print("slowed")
    
        if keys_pressed[ self.controls['up'] ]:
            self.vy = -self.speed * speed_mod
            self.direction = 0
        elif keys_pressed[ self.controls['right'] ]:
            self.vx = self.speed * speed_mod
            self.direction = 1
        elif keys_pressed[ self.controls['down'] ]:
            self.vy = self.speed * speed_mod
            self.direction = 2
        elif keys_pressed[ self.controls['left'] ]:
            self.vx = -self.speed * speed_mod
            self.direction = 3

            
        for event in keydown_events:
            if event.key == self.controls['shoot']:
                self.shoot()
        
    def update(self):
        self.set_image()
        self.move()
        self.check_edges()
        self.check_items()
        self.check_bullets()
        self.check_status()


class Wall(pygame.sprite.Sprite):
    def __init__(self, image, x, y):
        super().__init__()
        
        self.image = image
        self.rect = image.get_rect()
        self.rect.centerx = x
        self.rect.centery = y




class Gem(pygame.sprite.Sprite):
    def __init__(self, image, x, y):
        super().__init__()
        
        self.image = image
        self.rect = image.get_rect()
        self.rect.centerx = x
        self.rect.centery = y
        
    def apply(self, character):
        character.score += GEM_VALUE
        character.shot_speed += 1
        gem_snd.play()
        self.kill()



class Health_Up(pygame.sprite.Sprite):
    def __init__(self, image, x, y):
        super().__init__()
        
        self.image = image
        self.rect = image.get_rect()
        self.rect.centerx = x
        self.rect.centery = y

    def apply(self, character):
        character.health = PLAYER_MAX_HEALTH
        hp_get_snd.play()
        self.kill()
        

class Water(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        self.image = pygame.Surface([GRID_SIZE, GRID_SIZE])
        self.image.fill(WATER)
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.centery = y



class Shotgun(pygame.sprite.Sprite):
    def __init__(self, image, x, y):
        super().__init__()
        
        self.image = image
        self.rect = image.get_rect()
        self.rect.centerx = x
        self.rect.centery = y

    def apply(self, character):
        if character.guntype != "shotgun":
            character.guntype = "shotgun"
            shotpick_snd.play()
            self.kill()

        else:
            pass

class Rocket(pygame.sprite.Sprite):
    def __init__(self, image, x, y):
        super().__init__()
        
        self.image = image
        self.rect = image.get_rect()
        self.rect.centerx = x
        self.rect.centery = y

    def apply(self, character):
        if character.guntype != "rocket":
            character.guntype = "rocket"
            shotpick_snd.play()
            self.kill()

        else:
            pass

#class Turret(pygame.sprite.Sprite):
    #def__init__(self, image, x, y):
        #super().__init__()

        #self.image = image
        #self.rect = image.get_rect()
       # self.rect.centerx = x
       # self.rect.centery = y

    #def scan

class Bullet(pygame.sprite.Sprite):
    def __init__(self, image, x, y, vx, vy):
        super().__init__()
        
        self.image = image
        self.rect = image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.vx = vx
        self.vy = vy

    def move(self):
        self.rect.x += self.vx
        self.rect.y += self.vy

    def check_edges(self):
        if (self.rect.bottom < 0 or self.rect.top > HEIGHT or
            self.rect.right < 0 or self.rect.left > WIDTH):
            self.kill()

    def check_walls(self):
        hits = pygame.sprite.spritecollide(self, walls, False)

        if len(hits) > 0:
            self.kill()

    def update(self):
        self.move()
        self.check_walls()
        self.check_edges()


# Debugging functions
def draw_grid(surface):
    for x in range(0, WIDTH, GRID_SIZE):
        pygame.draw.line(surface, LIGHT_GRAY, [x, 0], [x, HEIGHT], 1)
    for y in range(0, HEIGHT, GRID_SIZE):
        pygame.draw.line(surface, LIGHT_GRAY, [0, y], [WIDTH, y], 1)

def draw_rects(surface):
    all_sprites = pygame.sprite.Group()
    all_sprites.add(players, walls, items, bullets)
    for s in all_sprites:
        pygame.draw.rect(surface, LIGHT_GRAY, s.rect, 1)


# Game helper functions        
def draw_text(surface, text, font, color, loc, anchor='topleft'):
    text = str(text)
    text = font.render(text, True, color)
    rect = text.get_rect()

    if   anchor == 'topleft'     : rect.topleft = loc
    elif anchor == 'bottomleft'  : rect.bottomleft = loc
    elif anchor == 'topright'    : rect.topright = loc
    elif anchor == 'bottomright' : rect.bottomright = loc
    elif anchor == 'midtop'      : rect.midtop = loc
    elif anchor == 'midleft'     : rect.midleft = loc
    elif anchor == 'midbottom'   : rect.midbottom = loc
    elif anchor == 'midright'    : rect.midleft = loc
    elif anchor == 'center'      : rect.center = loc
    
    surface.blit(text, rect)
        
def display_stats(surface):

    draw_text(surface, p1.score, font_md, WHITE, [24, 24], anchor='topleft')
    draw_text(surface, p2.score, font_md, WHITE, [WIDTH - 24, 24], anchor='topright')

    x1 = 72
    y1 = 24
    for _ in range(0, p1.health):
        window.blit(hp_img, [x1, y1])
        x1 += 48

    x2 = 1528
    y2 = 24
    for _ in range(0, p2.health):
        x2 -= 48
        window.blit(hp_img, [x2, y2])

def setup():
    global p1, p2, players, walls, items, bullets, water, obstacles, TOTAL_SHOTS, WALL_TIMER
    
    players = pygame.sprite.Group()
    walls = pygame.sprite.Group()
    items = pygame.sprite.Group()
    bullets = pygame.sprite.Group()
    water = pygame.sprite.Group()
    obstacles = pygame.sprite.Group()

    x1 = P1_LOC[0] * GRID_SIZE + GRID_SIZE // 2
    y1 = P1_LOC[1] * GRID_SIZE + GRID_SIZE // 2
    p1 = Character(p1_images, x1, y1, P1_CONTROLS)

    x2 = P2_LOC[0] * GRID_SIZE + GRID_SIZE // 2
    y2 = P2_LOC[1] * GRID_SIZE + GRID_SIZE // 2
    p2 = Character(p2_images, x2, y2, P2_CONTROLS)
    players.add(p1, p2)

    for loc in WALL_LOCS:
        x = loc[0] * GRID_SIZE + GRID_SIZE // 2
        y = loc[1] * GRID_SIZE + GRID_SIZE // 2
        w = Wall(wall_img, x, y)
        walls.add(w)
        obstacles.add(w)

    for loc in GEM_LOCS:
        x = loc[0] * GRID_SIZE + GRID_SIZE // 2
        y = loc[1] * GRID_SIZE + GRID_SIZE // 2
        g = Gem(gem_img, x, y)
        items.add(g)

    for loc in HP_LOCS:
        x = loc[0] * GRID_SIZE + GRID_SIZE // 2
        y = loc[1] * GRID_SIZE + GRID_SIZE // 2
        hp = Health_Up(hp_img, x, y)
        items.add(hp)

    for loc in WATER_LOCS:
        x = loc[0] * GRID_SIZE + GRID_SIZE // 2
        y = loc[1] * GRID_SIZE + GRID_SIZE // 2
        wa = Water(x, y)
        water.add(wa)
        obstacles.add(wa)

    for loc in SHOTGUN_LOCS:
        x = loc[0] * GRID_SIZE + GRID_SIZE // 2
        y = loc[1] * GRID_SIZE + GRID_SIZE // 2
        s = Shotgun(shotgun_img, x, y)
        items.add(s)

    for loc in ROCKET_LOCS:
        x = loc[0] * GRID_SIZE + GRID_SIZE // 2
        y = loc[1] * GRID_SIZE + GRID_SIZE // 2
        r = Rocket(rocket_img, x, y)
        items.add(r)

    TOTAL_SHOTS = 0
    WALL_TIMER = FPS * 35
        
# Game stages
def start():
    window.fill(BLACK)
    draw_text(window, TITLE, font_title, WHITE, [WIDTH // 2, HEIGHT // 2], 'midbottom')
    draw_text(window, "Press space to play", font_sm, WHITE, [WIDTH // 2, HEIGHT // 2], 'midtop')

def instruction():
    window.fill(BLACK)
    window.blit(instructions_img, [0, 0])

def pause():
    draw_text(window, "PAUSED", font_md, WHITE, [WIDTH // 2, HEIGHT // 2], 'midtop')

def end():
    draw_text(window, "Game over", font_md, WHITE, [WIDTH // 2, HEIGHT // 2], 'midtop')
    draw_text(window, "Total shots: " + str(TOTAL_SHOTS), font_md, WHITE, [WIDTH // 2, HEIGHT // 2], 'midbottom')

    
# Game loop
        
def run():
    global WALL_TIMER
    grid_on = False
    rect_on = False
    running = True
    stage = START

    
    while running:
        # Input handling
        keydown_events = []
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_F1:
                    grid_on = not grid_on
                elif event.key == pygame.K_F2:
                    rect_on = not rect_on
                elif stage == START and event.key == pygame.K_SPACE:
                    stage = PLAYING
                elif stage == START and event.key == pygame.K_i:
                    stage = INSTRUCTIONS
                elif stage == INSTRUCTIONS and event.key == pygame.K_SPACE:
                    stage = PLAYING
                elif stage == INSTRUCTIONS and event.key == pygame.K_RETURN:
                    stage = START
                elif stage == PLAYING and event.key == pygame.K_p:
                    stage = PAUSE
                elif stage == PAUSE and event.key == pygame.K_p:
                    stage = PLAYING
                elif stage == END and event.key == pygame.K_SPACE:
                    stage = START
                    setup()
                else:
                    keydown_events.append(event)

        keys_pressed = pygame.key.get_pressed()
            
        # Game logic

        if stage == PLAYING:
            for player in players:
                player.process_input(keys_pressed, keydown_events)
                
            players.update()
            bullets.update()
            if len(players) == 1:
                stage = END

        if WALL_TIMER == 10:
            for w in walls:
                w.kill()

        else:
            WALL_TIMER -= 1
    
       
        # Drawing code
        window.fill(TILE)
        if rect_on : draw_rects(window)
        if grid_on : draw_grid(window)

        items.draw(window)
        players.draw(window)
        
        water.draw(window)
        walls.draw(window)
        
        
        bullets.draw(window)
        display_stats(window)


        if stage == START:

            start()

        elif stage == END:

            end()

        elif stage == INSTRUCTIONS:

            instruction()

        elif stage == PAUSE:

            pause()
        

        # Update display
        pygame.display.update()
        clock.tick(FPS)


# Go!
if __name__ == "__main__":
    setup()
    run()
    pygame.quit()

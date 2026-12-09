from pygame import *
from random import randint
from time import time as timer

mixer.init()
mixer.music.load('fire.ogg')
mixer.music.play()
fire_sound = mixer.Sound('fire.ogg')

font.init()
font1 = font.Font('Montserrat', 80)
winning = font1.render('YOU WIN!', True, (255, 255, 255))
losing = font1.render('YOU LOSE!', True, (180, 0 ,0))
font2 = font.Font('Montserrat', 32)

img_back = 'Jupiters_moon.jpg'
img_bullet = "Missle.png"
img_player = 'rocket.png'
img_enemy = 'ufo.png'
img_met = 'meteor.png'
  
score = 0
lose = 0
max_lost = 3
goal = 20
life = 3

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        sprite.Sprite.__init__(self)
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
    def fire(self):
        bullet = Bullet(img_bullet, self.rect.centerx, self.rect.top, 15, 20, -15)
        bullets.add(bullet)

class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lose
        if self.rect.y > win_height:
            self.rect.x = randint(80, win_width - 80)
            self.rect.y = 0
            lose = lose + 1

class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()

win_width = 700
win_height = 500
display.set_caption("The Space Odyssey")
window = display.set_mode((win_width, win_height))
background = transform.scale(image.load(img_back), (win_width, win_height))
ship = Player(img_player, 5, win_height - 100, 80, 100, 10)

enemies = sprite.Group()
for i in range(1, 8):
    enemy = Enemy(img_enemy, randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
    enemies.add(enemy)

meteors = sprite.Group()
for i in range(1, 3):
    meteor = Enemy(img_met, randint(30, win_width - 30), -40, 80, 50, randint(1, 7))
    meteors.add(meteor)

bullets = sprite.Group()
finish = False
run = True
rel_time = False
num_fire = 0

while run:
    for e in event.get():
        if e.type == QUIT:
            run = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                if num_fire <= 5 and rel_time == False:
                    num_fire = num_fire + 1
                    # num_fire += 1
                    fire_sound.play()
                    ship.fire()
                
                if num_fire > 5 and rel_time == False:
                    last_time = timer()
                    rel_time = True
    if not finish:
        window.blit(background, (0,0))

        ship.update()
        enemies.update()
        meteors.update()
        bullets.update()

        ship.reset()
        enemies.draw(window)
        meteors.draw(window)
        bullets.draw(window)

        if rel_time == True:
            now_time = timer()
            if now_time - last_time < 3:
                reload = font2.render('Reloading...', 1, (150, 0, 0))
                window.blit(reload, (260, 460))
            else:
                num_fire = 0
                rel_time = False

        collisions = sprite.groupcollide(enemies, bullets, True, True)

        for c in collisions:
            score = score + 1
            enemy = Enemy(img_enemy, randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
            enemies.add(enemy)
        
        if sprite.spritecollide(ship, enemies, False) or sprite.spritecollide(ship, meteors, False):
            sprite.spritecollide(ship, enemies, True)
            sprite.spritecollide(ship, meteors, True)
            life = life - 1
            # life -= 1
        
        if life == 0 or lose >= max_lost:
            finish = True 
            window.blit(losing, (200, 200))
        
        # if sprite.spritecollide(ship, enemies, False) or lose >= max_lost:
        #     finish = True
        #     window.blit(losing, (200, 200))
        
        if score >= goal:
            finish = True
            window.blit(winning, (200, 200))
        
        text_score = font2.render('Score: ', str(score), 1, (255, 255, 255))
        window.blit(text_score, (10, 10))

        text_lose = font2.render('Missed: ', str(lose), 1, (255, 255, 255))
        window.blit(text_lose, (10, 10))

        if life == 3:
            life_color = (0, 150, 0)
        elif life == 2:
            life_color = (150, 150, 0)
        elif life == 1:
            life_color = (150, 0, 0)

        text_life = font1.render(str(life), 1, life_color)
        window.blit(text_life, (650, 10))

        display.update()
    
    else:
        finish = False
        score = 0
        lose = 0
        num_fire = 0
        life = 3
        for b in bullets:
            b.kill()
        for e in enemies:
            e.kill()
        for m in meteors:
            m.kill()
        
        time.delay(3000)
        for i in range(1, 6):
            enemy = Enemy(img_enemy, randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
            enemies.add(enemy)
        for i in range(1, 3):
            meteor = Enemy(img_met, randint(30, win_width - 30), -40, 80, 50, randint(1, 7))
            meteors.add(meteor)

    time.delay(50)
    





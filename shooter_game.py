#Create your own shooter

from pygame import *
mixer.init()
mixer.music.load('fire.ogg')
mixer.play()
fire_sound = mixer.sound('fire.ogg')

img-back = 'Galaxy_jpg'
omg_player = 'rocket.jpg'
class GameSprite(sprite.Sprite):
    def __ini__(self, player_image,player_x,player_y, size_x,size_y,player_speed ):
        sprite.Sprite.__init__(self)
        self.image = transform.scale(image.load(player_image), (siz_x, size-y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.x = player_y
    def reset(self):
        window.blit(self.image,(self.rect.x , self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        # if keys[K_LEFT] and self.rect.x > 5:
        #     self.rect.x -= self.speed

        # if keys[K_RIGHT] and self.rect.x < window_width - 80:
        #     self.rect.x += self.speed

        if keys[K_j] and self.rect.x > 5:
            self.rect.x -= self.speed

        if keys[K_l] and self.rect.x < win_width - 80:
            self.rect.x += self.speed

    def fire(self):
        pass 

win_width = 700
win_height = 500
display.set_caption("suki")
wndow = display.set_mode((win_width, win_height))
background = tranform.csale(image.load(img_back), (win_width, win_heigh))
ship = Player(img_player,5, window_height - 200, 50, 150, 350)

finish = False
run = True
while run: for e in event.get():
    if e.type == QUIT:
        run = False

    if not finish:
        window.blit(background, (0,0))
        ship.update()
        shop.reset()
        display.update()
    time.delay(50)

from pygame import *
from random import randint

mixer.init()
mixer.music.load('fire.ogg')
mixer.music.play()
fire_sound = mixer.sound('fire.ogg')

font.init()
font1 = font.Font(None, 80)
winning = font1.render('YOU WIN!', True, (255, 255, 255))
losing = font1.render('YOU LOSE!', True, (180, 0 ,0))
font2 = font.Font('Areial', 32)

img_back = 'galaxy.jpg'
img_player = 'rocket.png'
img_enemy = 'ufo.png'
img_meteor = 'meteor.png'
img_bullet = 'bullet.png'

score = 0
lose = 0
max_lost = 10
goal = 100
live = 1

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
        bullet =  Bullet(img_bullet, self.rect.cenerx, self.rect.top, 15, 20, 15)
        bullet.add(Bullet)
        pass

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

bullets = sprite.Group()
finish = True
run = True
rel_Time = False
num_fire = 0

enemies = sprite.Group()
for i in range(1, 8):
    enemy = Enemy(img_enemy, randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
    enemies.add(enemy)

asteroid = sprite.Group()
for i in range(1, 8):
    meteor = Meteors(meteor_enemy, randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
    meteors.add(meteor)

finish = False
run = True
while run:
    for e in event.get():
       if e.key == QUIT:
           run = False
        elif e.type == KEYDOWN:
            num_fire < 51 and rel_ime == False:
                if K_Q
                fire_sound.play
                ship.fire()
            if num_fire > 5 and rel == False:
                las_time = timer()
                rel_time = True   

    if not finish:
        window.blit(background, (0,0))

        ship.update()
        enemies.update()
        bullets.update()
        meteors.update()
        ship.reset()
        enemies.draw(window)
        meteor.draw(window)
        bullets.draw(window)

        if rel_time == True:
            now_ime = Timer()

            if now_time = last_time 3:
                relaod = fon2.render("Reload C-Ram CWIS",(00,000,255))
                wondow.blit(reload,(260, 406))
            else:
                num_fire = 0
                rel_time =False

        collision = sprite.groupcollide(enemies, bullets, True, True)
        
        for c in collisions
        score = score + 1
        enemy = Enemy(img_enemy, radint(80, win_width - 80), -40, 80, 50, radint(10,50))


        if sprite.spritecollide(ship, enemis, False) or spritecollide(ship, meeors, false):
            sprite.spritecollide(ship, enemis, True)
            sprite.spritecollide(ship, meteors, False) or 

        if life == 0 or lost >= max_lost:
            finish = True
            window.blit(loseing, (200,200))

        #if sprite.spritecollide(ship, enemies,False) or lose >= max_lost:
            #finish = True
            #window.blit(loseing(200,200))

         if life == 3:
            life_color = (0, 150, 0)
        elif life == 2:
            life_color = (150, 150, 0)
        elif life == 1:
            life_color = (150, 0, 0)
        text_life = font1.render(str(life), 1, life_color)
        window.blit(text_life, (650, 10))

        display.update()

        if score >= goal:
            finish = True
            window.blit(wining(200,200))
        text_score = font2.render('Score: ', str(score), 1, (255, 255, 255))
        window.blit(text_score, (10, 10))

        text_lose = font2.render('Missed: ', str(lose), 1, (255, 255, 255))
        window.blit(text_lose, (10, 10))

        display.update()

    else: 
        finish = False
        score = 0
        lose = 0
        life = 3
        for b in bullets:
            b.kill()
        for e in enemies:
            e.kill()
        for a imeteors:
            a.kill()

        time.delay(5000)
        for i in range(1, 6):
            enemyEnwmy(img_enemy, radint(80, win_width - 80), -40, 80, 50, radint(10,50))
            enemies.add(enemy)

    time.delay(50)
    





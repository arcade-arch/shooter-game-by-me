#Create your own shooter

from pygame import *
from random import randint 
from time import time as timer

window = display.set_mode((700, 500))
display.set_caption("shooter game by by")
background = transform.scale(image.load("galaxy.jpg"), (700, 500))



#game loop
run = True
clock = time.Clock()
FPS = 60
lost = 0
score = 0
 
mixer.init()
mixer.music.load("space.ogg")
mixer.music.play()

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, coor_x, coor_y, width, heigh, speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (width, heigh))    
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.x = coor_x
        self.rect.y = coor_y 
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class player (GameSprite):
    def update (self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y >0:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y <500:
            self.rect.y += self.speed
        if keys[K_a] and self.rect.x >0:
            self.rect.x -= self.speed
        if keys[K_d] and self.rect.x <700:
            self.rect.x += self.speed

    def fire (self):
        bullet = Bullet("bullet.png",self.rect.centerx,self.rect.top,20, 30, 10)
        bullets.add(bullet)
    def nukelier (self):
        nukelier = Bullet("nukelier.png",self.rect.centerx,self.rect.top,60, 80, 8)
        nukeliers.add(nukelier)




class enemy (GameSprite):
    def update (self):
        global lost
        self.rect.y += self.speed  
        if self.rect.y >500:
            self.rect.y = 0
            self.rect.x = randint(0,620)
            self.speed = randint(1,5)
            lost = lost +1



class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed 
        if self.rect.y <0:
            self.kill()

class Explosion(sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.images = []
        for num in range(1, 6):
            img = image.load(f"img/exp{num}.png")
            img = transform.scale(img, (100, 100))
            self.images.append(img)
        self.index = 0
        self.image = self.images[self.index]
        self.rect = self.image.get_rect()
        self.rect.center = [x, y]
        self.counter = 0
    def update(self):
        explosion_speed = 4
        self.counter += 1
        if self.counter >= explosion_speed and self.index < len(self.images) - 1:
            self.counter = 0
            self.index += 1
            self.image = self.images[self.index]
        if self.index >= len(self.images) - 1 and self.counter >= explosion_speed:
            self.kill()

rocket = player("rocket.png", 10, 430, 80 ,100 , 10)
ufo1 = enemy ("ufo.png", randint(0,620), 10, 65,65 ,randint(1,5))
ufo2 = enemy ("ufo.png", randint(0,620), 10, 65,65 ,randint(1,5))
ufo3 = enemy ("ufo.png", randint(0,620), 10, 65,65 ,randint(1,5))
ufo4= enemy ("ufo.png", randint(0,620), 10, 65,65 ,randint(1,5))
ufo5 = enemy ("ufo.png", randint(0,620), 10, 65,65 ,randint(1,5))

bullets = sprite.Group()
nukeliers = sprite.Group()
ufos = sprite.Group()
ufos.add(ufo1)
ufos.add(ufo2)
ufos.add(ufo3)
ufos.add(ufo4)
ufos.add(ufo5)
explosions = sprite.Group()


font.init()
font1 = font.Font(None, 30)
font2 = font.Font(None, 70)
you_win = font2.render("Good game",True, (100,255,100))
you_lose = font2.render("Get Good",True, (255,0,0))

num_fire = 5
reload_time = False

finish = False
while run:
    window.blit(background,(0, 0))


    for e in event.get():
        if e.type == QUIT:
            run = False
        if e.type == KEYDOWN:
            if e.key == K_SPACE:
                if num_fire > 0 and reload_time == False:
                 rocket.fire()
                 num_fire -= 1
                if num_fire == 0 and reload_time == False:
                    reload_start = timer()
                    reload_time = True
            if e.key == K_q:
                rocket.nukelier()
    if not finish:
        collides = sprite.groupcollide(ufos, bullets, True, True)
        nukol = sprite.groupcollide(ufos, nukeliers, True, True)
        if reload_time == True:
            reload_end = timer(  )
            if reload_end - reload_start < 2:
                reload = font2.render("Reload . . .", 1, (250, 0, 0))
                window.blit(reload, (260, 460))
            else:
                num_fire = 5
                reload_time = False
        for ufo, bullet_list in collides.items():
            for bullet in bullet_list:
                hit_x, hit_y = bullet.rect.centerx, bullet.rect.top
                explosion = Explosion(hit_x, hit_y)
                explosions.add(explosion)
            score += 1
            new_ufo = enemy("ufo.png", randint(0, 620), 10, 65, 65, randint(1, 5))
            ufos.add(new_ufo)

        for c in nukol:
           score += 1
           ufo = enemy ("ufo.png", randint(0,620), 10, 65,65, randint(1,5))
           ufos.add(ufo)

        if score >= 30:
            window.blit(you_win,(230,200))
            finish = True

        if lost >= 10:
            window.blit(you_lose,(230,200))
            finish = True


        rocket.reset()
        rocket.update()
        explosions.draw(window)
        explosions.update()
        ufos.draw(window)
        ufos.update()
        bullets.draw(window)
        bullets.update()
        nukeliers.draw(window)
        nukeliers.update()
        
        lose = font1.render("Lost:"+str(lost), True, (250,225,225))
        scoree = font1.render("score:"+str(score), True, (250,225,225))
        window.blit(scoree, (10,10))
        window.blit(lose, (10 ,30))


        display.update()
    clock.tick(FPS)

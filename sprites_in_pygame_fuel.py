import pygame
import time

pygame.init()

WIDTH = 800
HEIGHT = 600
#set dimensions of the screen
screen= pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("sprites in pygame")
#main loop

rocket_fuel = int(input("how much rocket fuel do you want? \nsuggested amount 500-1500\n answer : "))
fuel_text = pygame.font.Font(None,30)

class Player(pygame.sprite.Sprite,):
    def __init__(self,rocket_fuel,fuel_render):
        super().__init__()
        self.image = pygame.image.load("rocket.png").convert_alpha()
        self.image = pygame.transform.scale(self.image,(70,100))
        self.rect = self.image.get_rect()
        self.rocket_fuel = rocket_fuel
        self.fuel_render = fuel_render

    def update(self,keypressed):
        if keypressed[pygame.K_UP] and self.rocket_fuel >=1:
            self.rect.move_ip(0,-5)
            self.rocket_fuel -=1
        if keypressed[pygame.K_RIGHT] and self.rocket_fuel >=1:
            self.rect.move_ip(5,0)
            self.rocket_fuel -=1
        if keypressed[pygame.K_DOWN] and self.rocket_fuel >=1:
            self.rect.move_ip(0,+5)
            self.rocket_fuel -=1
        if keypressed[pygame.K_LEFT] and self.rocket_fuel >=1:
            self.rect.move_ip(-5,0)
            self.rocket_fuel -=1
        
        
        if self.rect.left <= 0:
            self.rect.left = 0
        elif self.rect.right >= WIDTH:
            self.rect.right = WIDTH
        elif self.rect.bottom >= HEIGHT:
            self.rect.bottom = HEIGHT
        elif self.rect.top <= 0:
            self.rect.top = 0
            
        rocket_fuel = self.rocket_fuel
        print(f"Rocket fuel = {rocket_fuel}")
        self.fuel_render = fuel_text.render(f"rocket fuel = {rocket_fuel}", False,"white")
        screen.blit(self.fuel_render, (400,100))

        
sprites = pygame.sprite.Group()

def start_game():
    rocket1 = Player(rocket_fuel,fuel_text)
    sprites.add(rocket1)
    while True:
        #quit event to close the screen
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

        keypressed = pygame.key.get_pressed()

        spacebg = pygame.image.load("spacebg.png")

        rocket1.update(keypressed)
        screen.blit(spacebg,(0,0))
        sprites.draw(screen)
        screen.blit(rocket1.fuel_render, (300,100))
        pygame.display.update()



start_game()


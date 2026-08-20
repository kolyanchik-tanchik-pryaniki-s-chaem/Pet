import pygame as pg
from pygame import rect

# Инициализация pg
pg.init()

# Размеры окна
size = (900, 550)

f1 = pg.font.Font(None, 60)
def load_image(file, size):
    img = pg.image.load(file)
    img = pg.transform.scale(img, size)
    return img


size_icon = (80, 80)

income = 1000
def render1(text, font):
    text1 = font.render(text, True, (255, 255, 255))
    return text1

class Pet(pg.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = load_image("dog.png", (250,450))
        self.image_sad_face = load_image("sad_face.png", (220, 440))
        self.image_sick_face = load_image('sick_face.png', (220,440))
        self.image_happy_face = load_image('happy_face.png', (220,440))
        self.image_dissatisfied_face = load_image('ChatGPT Image 15 авг. 2026 г., 17_54_12.png', (150,100))
        self.rect = self.image.get_rect()
        self.rect.center = (450, 325)
    def draw(self,screen):
        screen.blit(self.image, self.rect)
    def unhappy(self, screen):
        screen.blit(self.image_sad_face, self.image.get_rect(center=(self.rect.centerx + 15 , 325)))
    def sick(self,screen):
        screen.blit(self.image_sick_face, self.image.get_rect(center=(self.rect.centerx + 15 , 325)))
    def happy(self, screen):
        screen.blit(self.image_happy_face, self.image.get_rect(center=(self.rect.centerx + 15 , 325)))
    def dissatisfied(self, screen):
        screen.blit(self.image_dissatisfied_face, self.image.get_rect(center=(self.rect.centerx + 50 , 475)))


class Button(pg.sprite.Sprite):
    def __init__(self, x, y, text1, size1=(200,70), size2=60):
        super().__init__()
        f1 = pg.font.Font(None, size2)
        self.number = 1
        self.time_delta = 40
        self.price = 100
        self.image_pressed = pg.image.load("button_clicked.png")
        self.just_image = pg.image.load("button.png")
        self.image_pressed, self.just_image = pg.transform.scale(self.image_pressed, size1), pg.transform.scale(self.just_image, size1)
        self.text = render1(text1, f1)
        self.text_rect = self.text.get_rect()
        self.image = self.just_image
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.text_rect.center = (x, y)
        self.pressed = False

    def update(self, events):
        pos = pg.mouse.get_pos()
        if events.type == pg.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(pos):
                self.pressed = True
                self.number += 1
        elif events.type == pg.MOUSEBUTTONUP:
                self.pressed = False
                self.number = 1
        if self.pressed:
            self.image = self.image_pressed
        else:
            self.image = self.just_image
    def draw(self,screen):
        screen.blit(self.image, self.rect)
        screen.blit(self.text, self.text_rect)
    def upgrade(self, money):
        global income
        if money > self.price and income > self.time_delta:
          money -= self.price
          income -= self.time_delta
          self.price *= 2
        elif income < self.time_delta:
            income = 1
            pg.time.set_timer(money_event, income)
        return money

money_event = pg.USEREVENT + 2
pg.time.set_timer(money_event, income)

FPS = 0
class Game:
    def __init__(self):

        # Создание окна
        self.screen = pg.display.set_mode(size)
        self.number = 1
        pg.display.set_caption("Виртуальный питомец")
        self.running = None
        self.background = pg.image.load("background.png")
        self.background_game = pg.image.load("game_background.png")
        self.background_game = pg.transform.scale(self.background_game, size)
        self.background = pg.transform.scale(self.background, size)
        self.happiness_image = load_image("happiness.png", size_icon)
        self.satiety_image = load_image("satiety.png", size_icon)
        self.health_image = load_image("health.png", size_icon)
        self.money_image = load_image("money.png", size_icon)
        self.happiness = 100
        self.satiety = 100
        self.health = 100
        self.money = 0
        self.button_food = Button(800, 130, 'Еда')
        self.button_cloth = Button(800, 220, 'Одежда')
        self.button_games = Button(800, 305, 'Игры')
        self.button_upgrade = Button(450,500, 'Улучшение', size1=(240,70))
        self.button_close = Button(800,100,'Закрыть')
        self.button_buy = Button(450, 300, 'Купить', size1=(180,50))
        self.button_next = Button(700, 400, 'Вперёд')
        self.button_back = Button(200, 400, 'Назад')
        self.t_shirt1 = pg.image.load('t-shirt.png')
        self.t_shirt1 = pg.transform.scale(self.t_shirt1, (250,300))
        self.pet = Pet()
        self.food_event = pg.USEREVENT + 1
        self.cloth_event = pg.USEREVENT + 3
        self.cloth_event_close = pg.USEREVENT + 4
        self.cloth_event1 = pg.event.Event(self.cloth_event)
        self.cloth_event_close1 = pg.event.Event(self.cloth_event_close)
        pg.time.set_timer(self.food_event, 2000)
        print(self.food_event)
        self.run()

    def run(self):
        while True:
            self.event()
            self.update()
            self.draw()
    def event(self):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                exit()
            elif event.type == pg.MOUSEBUTTONDOWN:
               if event.button == 1:
                self.money += 1
            elif event.type == money_event:
                self.money += 1
            elif event.type == self.food_event:
                self.satiety -= 1
                self.happiness -= 1
            elif event.type == self.cloth_event:
                self.running = 'cloth_icon'
            elif event.type == self.cloth_event_close:
                self.running = 0
            self.events = event

    def update(self):
        self.button_food.update(self.events)
        self.button_cloth.update(self.events)
        self.button_games.update(self.events)
        self.button_upgrade.update(self.events)
        if self.running == 'cloth_icon':
            self.button_close.update(self.events)
            self.button_next.update(self.events)
            self.button_back.update(self.events)
            self.button_buy.update(self.events)
        if self.button_upgrade.pressed:
            self.money = self.button_upgrade.upgrade(self.money)
        if self.button_cloth.pressed or self.button_games.pressed or self.button_food.pressed:
            pg.event.post(self.cloth_event1)
        if self.button_close.pressed:
            pg.event.post(self.cloth_event_close1)
    def draw(self):
        global FPS
        self.screen.blit(self.background, (0, 0))
        self.screen.blit(self.happiness_image, (10, 10))
        self.screen.blit(self.satiety_image, (10, 100))
        self.screen.blit(self.health_image, (10, 200))
        self.screen.blit(self.money_image, (750, 10))
        self.screen.blit(render1(str(self.money), f1), (830, 33))
        self.screen.blit(render1(str(self.happiness), f1), (90, 33))
        self.screen.blit(render1(str(self.satiety), f1), (90, 123))
        self.screen.blit(render1(str(self.health), f1), (90, 223))
        self.button_food.draw(self.screen)
        self.button_cloth.draw(self.screen)
        self.button_games.draw(self.screen)
        self.button_upgrade.draw(self.screen)
        self.pet.draw(self.screen)

        if self.satiety > 40 and self.health > 40:
          if self.happiness > 80 and self.happiness > 65:
            self.pet.happy(self.screen)
          elif self.happiness < 65 and self.happiness > 35:
            self.pet.unhappy(self.screen)
          elif self.happiness < 35:
            self.pet.dissatisfied(self.screen)
        else:
            self.pet.sick(self.screen)
        if self.running == 'cloth_icon':

            self.screen.blit(self.background_game, (0, 0))
            self.button_close.draw(self.screen)
            self.button_back.draw(self.screen)
            self.button_next.draw(self.screen)
            self.button_buy.draw(self.screen)
            if self.button_next.number == 2:

                  self.number += 1


            if self.number == 1:
               self.screen.blit(self.t_shirt1, (350, 50))
            print(self.number)
        pg.display.flip()


if __name__ == "__main__":
    Game()

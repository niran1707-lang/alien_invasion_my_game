"""This is a file where we intialize the alien"""
import pygame
from pygame.sprite import Sprite


class Alien(Sprite):
    """This is a class where we initalize the alien"""
    def __init__(self,ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.image_large = pygame.image.load("Game images/evil_alien.png")
        self.image = pygame.transform.smoothscale(self.image_large, (40, 30))
        self.rect = self.image.get_rect()
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

    def update(self):
        self.x += (self.settings.alien_speed * self.settings.fleet_direction)
        self.rect.x = self.x


    def check_edges(self):
        screen_rect = self.screen.get_rect()
        if self.rect.right >= screen_rect.right or self.rect.left <=0:
            return True

"""In the next lesson we will write dropping the fleet and changing direction. """
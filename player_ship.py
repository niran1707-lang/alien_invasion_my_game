import pygame
import settings

class Ship:
    """This is a class that manages the player's ship"""

    def __init__(self,ai_game):
        """This method initializes the ship in it's starting position"""
        self.screen = ai_game.screen
        self.screen_rect = ai_game.screen.get_rect()
        self.settings = ai_game.settings

        """Load the ship image and get it's rect"""
        self.image = pygame.image.load("Game images/spaceship1.png")
        self.rect = self.image.get_rect()
        """Start each new ship at the bottom center of the screen"""
        self.rect.midbottom = self.screen_rect.midbottom
        self.moving_right = False
        self.moving_left = False
        self.x = float(self.rect.x)

        # self.moving_right = False

    def update(self):
        """This updates the ship's based on the movement flag"""
        if self.moving_right and self.rect.right < self.screen_rect.right:
            self.x += self.settings.ship_speed

        if self.moving_left and self.rect.left > 0:
            self.x -= self.settings.ship_speed
        self.rect.x = self.x

    def blitme(self):
        """draws the ship at it's current location"""
        self.screen.blit(self.image,self.rect)
    def center_ship(self):
        self.rect.midbottom = self.screen_rect.midbottom
        self.x = float(self.rect.x)
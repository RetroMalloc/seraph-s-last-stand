import pygame

from settings import *

class Projectile(pygame.sprite.Sprite):
    def __init__(self, pos, groups, direction, speed, damage, surface):
        super().__init__(groups)

        self.image = surface
        self.rect = self.image.get_rect(center=pos)
        self.direction = direction
        self.damage = damage
        self.speed = speed

    def update(self, deltaTime):
        if self.rect.left >= SCREEN_WIDTH or self.rect.right < 0 or self.rect.bottom < 0 or self.rect.top > SCREEN_HEIGHT:
            self.kill()

        self.rect.center += self.direction * self.speed * deltaTime
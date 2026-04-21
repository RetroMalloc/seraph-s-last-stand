import pygame
import math

from entities.Projectile import Projectile

class Weapon(pygame.sprite.Sprite):
    def __init__(self, groups, player, player_projectiles):
        super().__init__(groups)

        self.player_projectile_image = pygame.image.load("resources/player_projectile.png").convert_alpha()
        self.player_projectiles = player_projectiles
        self.projectiles_speed = 800
        self.projectiles_damage = 1

        self.can_shoot = True
        self.shoot_cooldown = 500
        self.last_time_shoot = 0

        self.original_image = pygame.image.load("resources/weapon.png").convert_alpha()
        self.image = self.original_image
        self.rect = self.image.get_rect(center=(0,0))

        self.player = player

    def shoot(self):
        player_pos = pygame.math.Vector2(self.player.rect.center)
        mouse_pos = pygame.math.Vector2(pygame.mouse.get_pos())

        direction = mouse_pos - player_pos

        if direction.length() == 0:
            return
        
        direction = direction.normalize()

        Projectile(
            player_pos + direction * 30,
            [self.player_projectiles],
            direction,
            self.projectiles_speed,
            self.projectiles_damage,
            self.player_projectile_image
        )

    def followPlayer(self):
        player_pos = pygame.math.Vector2(self.player.rect.center)

        mouse_pos = pygame.math.Vector2(pygame.mouse.get_pos())

        direction = mouse_pos - player_pos

        if direction.length() > 0:
            direction = direction.normalize()

        angle = math.degrees(math.atan2(direction.y, direction.x))

        self.image = pygame.transform.rotate(self.original_image, -angle)

        offset = direction.normalize() * 30
        self.rect = self.image.get_rect(center=player_pos + offset)

    def update(self, deltaTime):
        self.followPlayer()

        current_time = pygame.time.get_ticks()

        mouse = pygame.mouse.get_pressed()
        if mouse[0] and self.can_shoot:
            self.shoot()
            self.can_shoot = False
            self.last_time_shoot = current_time

        if not self.can_shoot:
            if current_time - self.last_time_shoot >= self.shoot_cooldown:
                self.can_shoot = True
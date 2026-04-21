import pygame
import math, random

from entities.Projectile import Projectile
from components.HealthComponent import HealthComponent

class Enemy(pygame.sprite.Sprite):
    def __init__(self, pos, groups, player, player_projectiles, enemy_projectiles, projectile_image, surface):
        super().__init__(groups)

        self.origin_image = surface
        self.prjectile_image = projectile_image

        self.shoot_timer = 0
        self.projectile_speed = 300
        self.projectile_damage = 1

        self.image = self.origin_image
        self.rect = self.image.get_rect(center = pos)

        self.player = player
        self.player_projectiles = player_projectiles
        self.enemy_projectiles =enemy_projectiles

        self.speed = random.randint(10, 20)

        self.health = HealthComponent(5)

    def takeDamage(self):
        if self.health.is_dead:
            self.kill()

        for projectile in self.player_projectiles:
            if self.rect.colliderect(projectile.rect):
                self.health.damage(projectile.damage)
                projectile.kill()

    def moveToPlayer(self, deltaTime):
        direction = pygame.Vector2(
            self.player.rect.centerx - self.rect.centerx,
            self.player.rect.centery - self.rect.centery
        )

        if direction.length() != 0:
            direction = direction.normalize()

        self.rect.centerx += direction.x * self.speed * deltaTime
        self.rect.centery += direction.y * self.speed * deltaTime

        angle = math.degrees(math.atan2(-direction.y, direction.x))

        self.image = pygame.transform.rotate(self.origin_image, angle)
        self.rect = self.image.get_frect(center=self.rect.center)

    def shootToPlayer(self, deltaTime):
        self.shoot_timer += deltaTime

        if self.shoot_timer >= random.uniform(1.0, 3.0):
            self.shoot_timer = 0

            direction = pygame.Vector2(
                self.player.rect.centerx - self.rect.centerx,
                self.player.rect.centery - self.rect.centery,
            )

            if direction.length() != 0:
                direction = direction.normalize()

            Projectile(
                self.rect.center,
                [self.enemy_projectiles],
                direction,
                self.projectile_speed,
                self.projectile_damage,
                self.prjectile_image
            )


    def update(self, deltaTime):
        self.moveToPlayer(deltaTime)
        self.shootToPlayer(deltaTime)
        self.takeDamage()
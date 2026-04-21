import pygame

from components.HealthComponent import HealthComponent

class Player(pygame.sprite.Sprite):
    def __init__(self, pos, groups, obstacle_sprites, enemy_projectiles):
        super().__init__(groups)

        self.image = pygame.image.load("resources/player.png").convert_alpha()
        self.rect = self.image.get_rect(center = pos)

        self.speed = 200
        self.direction = pygame.math.Vector2()

        self.obstacle_sprites = obstacle_sprites

        self.enemy_projectiles = enemy_projectiles

        self.health = HealthComponent(37)

        self.on_ground = False
        self.is_jumping = False
        self.jump_height = 400
        self.gravity = 1300

    def input(self):
        keys = pygame.key.get_pressed()
        input_vector = pygame.math.Vector2(0, 0)

        if keys[pygame.K_d]:
            input_vector.x += 1

        if keys[pygame.K_a]:
            input_vector.x -= 1

        self.direction.x = input_vector.normalize().x if input_vector else input_vector.x

        if (keys[pygame.K_w] or keys[pygame.K_SPACE]) and self.on_ground:
            self.is_jumping = True
            self.on_ground = False

    def move(self, deltaTime):
        self.rect.x += self.direction.x * self.speed * deltaTime
        self.collision('x')

        self.direction.y += self.gravity / 2 * deltaTime
        self.rect.y += self.direction.y * deltaTime
        self.direction.y += self.gravity / 2 * deltaTime

        if self.is_jumping:
            self.direction.y = -self.jump_height
            self.rect.bottom -= 1

            self.is_jumping = False

        self.collision('y')

    def checkEnemeyProjectilesCollision(self):
        for prjectile in self.enemy_projectiles:
            if self.rect.colliderect(prjectile.rect):
                self.health.damage(prjectile.damage)
                prjectile.kill()

    def collision(self, axis):
        for obstacle in self.obstacle_sprites:
            if self.rect.colliderect(obstacle.rect):
                if axis == 'x':
                    if self.direction.x > 0:
                        self.rect.right = obstacle.rect.left
                    elif self.direction.x < 0:
                        self.rect.left = obstacle.rect.right
                else:
                    if self.direction.y > 0:
                        self.rect.bottom = obstacle.rect.top
                        self.on_ground = True
                    elif self.direction.y < 0:
                        self.rect.top = obstacle.rect.bottom

                    self.direction.y = 0

    def update(self, deltaTime):
        self.input()
        self.move(deltaTime)
        self.checkEnemeyProjectilesCollision()
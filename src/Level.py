import pygame, random

from utils import *
from settings import *
from Tile import Tile
from entities.Player import Player
from entities.Weapon import Weapon
from entities.Enemy import Enemy

class Level:
    def __init__(self):
        self.display_surface = pygame.display.get_surface()

        self.visible_sprites = pygame.sprite.Group()
        self.obstacle_sprites = pygame.sprite.Group()
        self.player_projectiles = pygame.sprite.Group()
        self.enemy_projectiles = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()

        self.enemy_image = pygame.image.load("resources/enemy.png").convert_alpha()
        self.enemy_projectile_image = pygame.image.load("resources/enemy_projectile.png").convert_alpha()

        self.is_paused = False
        self.currentUpgrades = []
        self.font = pygame.font.SysFont(None, 24)

        self.upgradesList = [
            {
                "name": "Aumenta vida em 5%",
                "effect": self.increasePlayerMaxHealth
            },
            {
                "name": "Restaura totlmente a vida",
                "effect": self.restoreFllPlayerHealth
            },
            {
                "name": "Aumenta a velocidade em 5%",
                "effect": self.increasePlayerSpeed
            }
        ]

        self.currentRound = 1

        self.createMap()
        self.createRound()

    def increasePlayerMaxHealth(self):
        self.player.health.max_health *= 1.05

    def restoreFllPlayerHealth(self):
        self.player.health.current_health = self.player.health.max_health

    def increasePlayerSpeed(self):
        self.player.speed *= 1.05

    def createMap(self):
        layout = import_csv("resources/map.csv")
        graphics = import_folder("resources/tiles")

        for row_index, row in enumerate(layout):
            for col_index, col in enumerate(row):
                if col == '-1':
                    continue
                
                x = col_index * TILE_SIZE
                y = row_index * TILE_SIZE

                surf = graphics[int(col)]
                Tile((x, y), [self.visible_sprites, self.obstacle_sprites], surf)

        self.player = Player((10, 10), [self.visible_sprites], self.obstacle_sprites, self.enemy_projectiles)
        Weapon([self.visible_sprites], self.player, self.player_projectiles)

    def createRound(self):
        for _ in range(0, self.currentRound + 2):
            Enemy((random.uniform(50, SCREEN_WIDTH - 50), 50), [self.visible_sprites, self.enemies], self.player, self.player_projectiles, self.enemy_projectiles, self.enemy_projectile_image, self.enemy_image)

    def blitPlayerHealthBar(self):
        bar_width = 200
        bar_height = 20
        x = 20
        y = 20

        health = self.player.health.current_health
        max_health = self.player.health.max_health
        ratio = health / max_health

        background_rect = pygame.Rect(x, y, bar_width, bar_height)
        pygame.draw.rect(self.display_surface, "red", background_rect, border_radius=10)

        current_rect = pygame.Rect(x, y, bar_width * ratio, bar_height)
        pygame.draw.rect(self.display_surface, "green", current_rect, border_radius=10)

        pygame.draw.rect(self.display_surface, "white", background_rect, 2, border_radius=10)
    
    def checkToStartNextRound(self):
        if len(self.enemies) <= 0 and not self.is_paused:
            self.is_paused = True
            self.enemy_projectiles.empty()
            self.player_projectiles.empty()
            self.currentUpgrades = random.sample(self.upgradesList, 2)
    
    def blitUpgradesSection(self):
        card_width = 250
        card_height = 400
        spacing = 40

        center_x = SCREEN_WIDTH // 2
        center_y = SCREEN_HEIGHT // 2

        card1 = pygame.Rect(0, 0, card_width, card_height)
        card2 = pygame.Rect(0, 0, card_width, card_height)

        card1.center = (
            center_x - (card_width // 2) - (spacing // 2),
            center_y
        )

        card2.center = (
            center_x + (card_width // 2) + (spacing // 2),
            center_y
        )

        pygame.draw.rect(self.display_surface, "#1B1B1B", card1, border_radius=10)
        pygame.draw.rect(self.display_surface, "#1B1B1B", card2, border_radius=10)

        upgrade1 = self.currentUpgrades[0]
        upgrade2 = self.currentUpgrades[1]

        text1 = self.font.render(upgrade1["name"], True, "white")
        self.display_surface.blit(text1, (card1.x + 10, card1.y + 10))

        text2 = self.font.render(upgrade2["name"], True, "white")
        self.display_surface.blit(text2, (card2.x + 10, card2.y + 10))

        mouse_pos = pygame.mouse.get_pos()
        mouse_buttons = pygame.mouse.get_pressed()
        if card1.collidepoint(mouse_pos) and mouse_buttons[2]:
            upgrade1["effect"]()

            self.currentRound += 1
            self.createRound()
            self.is_paused = False

        if card2.collidepoint(mouse_pos) and mouse_buttons[2]:
            upgrade2["effect"]()

            self.currentRound += 1
            self.createRound()
            self.is_paused = False

    def run(self, deltaTime):
        if not self.is_paused:
            self.visible_sprites.update(deltaTime)
            self.player_projectiles.update(deltaTime)
            self.enemy_projectiles.update(deltaTime)
            self.checkToStartNextRound()
        else:
            self.blitUpgradesSection()

        self.visible_sprites.draw(self.display_surface)
        self.player_projectiles.draw(self.display_surface)
        self.enemy_projectiles.draw(self.display_surface)

        self.blitPlayerHealthBar()
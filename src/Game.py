import pygame
import sys

from settings import *
from Level import Level

class Game:
    def __init__(self):
        pygame.init()

        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(SCREEN_NAME)

        self.clock = pygame.time.Clock()

        self.level = Level()

    def run(self):
        while True:
            deltaTime = self.clock.tick(60) / 1000

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            self.screen.fill("black")

            self.level.run(deltaTime)

            pygame.display.update()
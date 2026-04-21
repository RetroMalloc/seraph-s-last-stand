from csv import reader

import pygame
import os

def import_csv(path):
    map = []
    with open(path) as file:
        layout = reader(file, delimiter=',')
        for row in layout:
            map.append(list(row))
    return map

def import_folder(path):
    surfaces = []

    for _, _, images in os.walk(path):
        for image in images:
            full_path = path + '/' + image
            image_surf = pygame.image.load(full_path).convert_alpha()
            surfaces.append(image_surf)

    return surfaces
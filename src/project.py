import json
import random
import os

import pygame

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
SAVE_FILE = os.path.join(ROOT, "save.json")
WIDTH, HEIGHT = 1000, 690
COLLECTION_AREA = pygame.Rect(22, 145, 946, 530)
WATER = pygame.Rect(22, 210, 686, 444)
PLAY_AREA = pygame.Rect(22, 142, 686, 512)
SURFACE = WATER.top
BOTTOM = WATER.bottom - 28
INK = (0, 0, 0)
PAPER = (255, 255, 255)
SAND = (233, 209, 137)
WHITE = (255, 255, 255)
MUTED = (95, 95, 95)
TEAL = (20, 87, 150)



import json
import random
import os

import pygame

from creatures import (PACK_RARITIES, RARITIES, DROP_CHANCES,
                       CREATURES, CREATURE_RARITY, COLORS, filename,
                       random_pack, open_pack)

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

def load_save(path):
    inventory = {}
    collection = {}

    for rarity in PACK_RARITIES:
        inventory[rarity] = 0

    for name in CREATURE_RARITY:
        collection[name] = 0

    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

        for rarity in inventory:
            amount = data["packs"].get(rarity, 0)
            if type(amount) is int and amount >= 0:
                inventory[rarity] = amount

        for name in collection:
            amount = data["collection"].get(name, 0)
            if type(amount) is int and amount >= 0:
                collection[name] = amount

    except FileNotFoundError:
        pass
    except (OSError, ValueError, AttributeError, TypeError, KeyError):
        print("Could not read save file.")

    return inventory, collection
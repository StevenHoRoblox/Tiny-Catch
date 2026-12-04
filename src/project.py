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

class Game:
    def __init__(self, save_file=SAVE_FILE):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Tiny Catch")
        self.clock = pygame.time.Clock()
        self.fonts = {}

        for size in [14, 16, 18, 20, 24, 28, 34, 44]:
            self.fonts[size] = pygame.font.Font(None, size + 5)

        self.images = {}

        for name in CREATURE_RARITY:
            path = os.path.join(ASSETS, "creatures", filename(name))
            self.images[name] = pygame.image.load(path).convert_alpha()

        self.pack_images = {}

        for rarity in PACK_RARITIES:
            path = os.path.join(ASSETS, "packs", filename(rarity))
            self.pack_images[rarity] = pygame.image.load(path).convert_alpha()

        self.save_file = str(save_file)
        self.inventory, self.collection = load_save(self.save_file)
        self.save_error = False
        self.running = True
        self.page = "Fishing"
        self.hook_x = float(PLAY_AREA.centerx)
        self.hook_y = float(SURFACE - 6)
        self.rod_x = self.hook_x
        self.cast_state = "ready"
        self.caught = None
        self.packs = []
        self.toast = "Ready to fish."
        self.spin = None
        self.scroll = 0
        self.spawn_packs()
    
    def save(self):
        try:
            temp = os.path.splitext(self.save_file)[0] + ".tmp"
            data = {"packs": self.inventory, "collection": self.collection}

            with open(temp, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=2)

            os.replace(temp, self.save_file)
            self.save_error = False

        except OSError:
            self.save_error = True
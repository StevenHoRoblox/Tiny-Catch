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

    def text(self, wording, x, y, size=18, color=INK, center=False):
        image = self.fonts[size].render(str(wording), True, color)
        rect = image.get_rect()

        if center:
            rect.center = (x, y)
        else:
            rect.topleft = (x, y)

        self.screen.blit(image, rect)

    def panel(self, rect, color=PAPER, outline=INK):
        pygame.draw.rect(self.screen, color, rect)
        pygame.draw.rect(self.screen, outline, rect, 2)

    def sprite(self, image, rect):
        width, height = image.get_size()
        ratio = min(rect.width / width, rect.height / height)
        dimensions = (int(width * ratio), int(height * ratio))
        scaled = pygame.transform.scale(image, dimensions)
        self.screen.blit(scaled, scaled.get_rect(center=rect.center))

    def button(self, rect, label, active=True, selected=False):
        fill = (235, 235, 235)
        color = INK

        if not active:
            fill = (190, 190, 190)
            color = MUTED
        elif selected:
            fill = (255, 240, 130)
        elif rect.collidepoint(pygame.mouse.get_pos()):
            fill = (192, 222, 255)

        self.panel(rect, fill)
        self.text(label, rect.centerx, rect.centery, 18, color, True)

        def spawn_packs(self):
        self.packs.clear()

        for i in range(9):
            rarity = random_pack()
            tier = PACK_RARITIES.index(rarity)
            min_depth = [45, 85, 150, 240][tier]
            y = random.randint(SURFACE + min_depth, BOTTOM - 22)
            x = PLAY_AREA.left + 42 + i * (PLAY_AREA.width - 84) / 8

            self.packs.append({
                "rarity": rarity,
                "x": x,
                "y": y,
                "vx": random.choice([-1, 1]) * (32 + 19 * tier)
            })

    def pack_position(self, pack):
        return (int(pack["x"]), int(pack["y"]))
    def cast(self):
        if self.page != "Fishing" or self.cast_state != "ready":
            return

        self.rod_x = self.hook_x
        self.cast_state = "down"
        self.caught = None
        self.toast = "Fishing..."
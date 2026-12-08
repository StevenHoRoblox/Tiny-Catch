import json
import random
import os

import pygame

from creatures import (PACK_RARITIES, RARITIES, DROP_CHANCES,
                       CREATURES, CREATURE_RARITY, COLORS, filename,
                       random_pack, open_pack)

SRC_FOLDER = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC_FOLDER)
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
        self.hook_x = PLAY_AREA.centerx
        self.hook_y = SURFACE - 6
        self.rod_x = self.hook_x
        self.cast_state = "ready"
        self.caught = None
        self.packs = []
        self.toast = "Ready to fish."
        self.spin = None
        self.scroll = 0
        rows = (len(self.collection) + 3) // 4
        self.collection_height = rows * 129
        self.spawn_packs()

    def save(self):
        try:
            data = {"packs": self.inventory, "collection": self.collection}
            with open(self.save_file, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=2)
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
        image_rect = image.get_rect().fit(rect)
        scaled = pygame.transform.scale(image, image_rect.size)
        self.screen.blit(scaled, image_rect)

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
        depths = [45, 85, 150, 240]
        for i in range(9):
            rarity = random_pack()
            tier = PACK_RARITIES.index(rarity)
            min_depth = depths[tier]
            y = random.randint(SURFACE + min_depth, BOTTOM - 22)
            x = PLAY_AREA.left + 42 + i * (PLAY_AREA.width - 84) / 8
            self.packs.append({"rarity": rarity, "x": x, "y": y,
                               "vx": random.choice([-1, 1]) * (32 + 19 * tier)})

    def cast(self):
        if self.page != "Fishing" or self.cast_state != "ready":
            return
        self.rod_x = self.hook_x
        self.cast_state = "down"
        self.caught = None
        self.toast = "Fishing..."

    def start_spin(self, rarity):
        if self.spin or self.inventory[rarity] <= 0:
            return
        self.inventory[rarity] -= 1
        fish = open_pack(rarity)
        new = self.collection[fish] == 0
        self.collection[fish] += 1
        self.save()
        pool = []
        for i in range(len(RARITIES)):
            if DROP_CHANCES[rarity][i] > 0 and RARITIES[i] != "Unknown":
                pool.extend(CREATURES[RARITIES[i]])
        self.spin = {"fish": fish, "pack": rarity, "elapsed": 0.0,
                     "display": fish, "next_flash": 0.0, "new": new, "pool": pool}

    def pack_position(self, pack):
        return (int(pack["x"]), int(pack["y"]))

    def update(self, dt, steer=0):
        if self.spin:
            spin = self.spin
            spin["elapsed"] += dt
            if spin["elapsed"] < 2.5 and spin["elapsed"] >= spin["next_flash"]:
                spin["display"] = random.choice(spin["pool"])
                spin["next_flash"] = spin["elapsed"] + 0.13
            elif spin["elapsed"] >= 2.5:
                spin["display"] = spin["fish"]

        for pack in self.packs:
            pack["x"] += pack["vx"] * dt
            if pack["x"] > PLAY_AREA.right - 30:
                pack["x"] = PLAY_AREA.right - 30
                pack["vx"] *= -1
            elif pack["x"] < PLAY_AREA.left + 30:
                pack["x"] = PLAY_AREA.left + 30
                pack["vx"] *= -1
        if self.page == "Fishing":
            speed = 250
            if self.cast_state == "ready":
                speed = 310
            self.hook_x += steer * speed * dt
            if self.hook_x < PLAY_AREA.left + 24:
                self.hook_x = PLAY_AREA.left + 24
            elif self.hook_x > PLAY_AREA.right - 24:
                self.hook_x = PLAY_AREA.right - 24
        if self.cast_state == "ready":
            self.rod_x = self.hook_x
            return
        if self.cast_state == "down":
            self.hook_y += 175 * dt
            if self.hook_y >= BOTTOM:
                self.cast_state = "up"
        elif self.cast_state == "up":
            self.hook_y -= 200 * dt
            if self.hook_y <= SURFACE - 6:
                self.hook_y = SURFACE - 6
                self.cast_state = "ready"
                if self.caught:
                    self.inventory[self.caught] += 1
                    self.toast = "Caught a " + self.caught + " Pack!"
                    self.save()
                else:
                    self.toast = "No catch."
                self.caught = None
                self.spawn_packs()
                return
        if not self.caught:
            hook = pygame.Rect(int(self.hook_x) - 12, int(self.hook_y) - 12, 24, 24)
            for pack in self.packs:
                target = pygame.Rect(0, 0, 42, 58)
                target.center = self.pack_position(pack)
                if hook.colliderect(target):
                    self.caught = pack["rarity"]
                    self.packs.remove(pack)
                    self.cast_state = "up"
                    self.toast = "Reeling in a " + self.caught + " Pack!"
                    break

    def tabs(self):
        tabs = []
        pages = ["Fishing", "Packs", "Collection"]
        for i in range(len(pages)):
            rect = pygame.Rect(22 + i * 147, 80, 138, 43)
            tabs.append((rect, pages[i]))
        return tabs

    def header(self):
        self.text("Tiny Catch", 23, 15, 44)
        unique = 0
        for name in self.collection:
            if self.collection[name] > 0:
                unique += 1
        self.text(f"{unique}/{len(self.collection)} discovered", 895, 38, 20, center=True)
        for rect, page in self.tabs():
            self.button(rect, page, selected=(self.page == page))
        count = sum(self.inventory.values())
        self.text(f"Unopened packs: {count}", 755, 94, 20)
        pygame.draw.line(self.screen, INK, (22, 132), (978, 132), 2)

    def draw_water(self):
        self.panel(PLAY_AREA, (152, 210, 254))
        shades = [(70, 185, 245), (45, 150, 220), (35, 115, 200), (28, 77, 150)]
        for i, shade in enumerate(shades):
            top = SURFACE + i * 111
            pygame.draw.rect(self.screen, shade, (WATER.left + 2, top,
                             WATER.width - 4, min(111, WATER.bottom - top - 2)))
        pygame.draw.rect(self.screen, SAND, (WATER.left+2, WATER.bottom-17,
                                              WATER.width-4, 15))
        pygame.draw.rect(self.screen, INK, PLAY_AREA, 2)

        x = int(self.rod_x)
        pygame.draw.polygon(self.screen, (151, 94, 52),
                            [(x-36, SURFACE-24), (x+36, SURFACE-24),
                             (x+22, SURFACE-4), (x-23, SURFACE-4)])
        pygame.draw.polygon(self.screen, INK,
                            [(x-36, SURFACE-24), (x+36, SURFACE-24),
                             (x+22, SURFACE-4), (x-23, SURFACE-4)], 2)
        pygame.draw.line(self.screen, INK, (x-17, SURFACE-25), (x, SURFACE-53), 4)
        hook = (int(self.hook_x), int(self.hook_y))
        pygame.draw.line(self.screen, INK, (x, SURFACE-53), hook, 2)
        for pack in self.packs:
            rect = pygame.Rect(0, 0, 42, 58)
            rect.center = self.pack_position(pack)
            self.sprite(self.pack_images[pack["rarity"]], rect)
        if self.caught:
            rect = pygame.Rect(0, 0, 47, 64)
            rect.midtop = (hook[0], hook[1] + 6)
            self.sprite(self.pack_images[self.caught], rect)
        pygame.draw.lines(self.screen, INK, False,
                          [(hook[0], hook[1]-5), (hook[0], hook[1]+7),
                           (hook[0]+6, hook[1]+7), (hook[0]+6, hook[1]+2)], 3)

    def fishing_page(self):
        self.draw_water()
        self.panel(pygame.Rect(723, 142, 255, 512))
        self.text("Move: A / D or arrow keys", 740, 173, 16)
        cast_label = "Fishing..."
        if self.cast_state == "ready":
            cast_label = "Cast [SPACE]"
        self.button(pygame.Rect(740, 283, 220, 46), cast_label,
                    active=self.cast_state == "ready")
        self.text("Pack inventory", 740, 351, 24)
        for i, rarity in enumerate(PACK_RARITIES):
            y = 383 + i * 46
            self.sprite(self.pack_images[rarity], pygame.Rect(742, y, 25, 34))
            self.text(rarity, 779, y+5, 18, COLORS[rarity])
            self.text(str(self.inventory[rarity]), 945, y+6, 18, center=True)
        self.button(pygame.Rect(740, 588, 220, 46), "Open packs [P]")
        self.text(self.toast, 24, 665, 16, TEAL)

    def pack_rect(self, i):
        return pygame.Rect(22 + i * 242, 156, 229, 266)

    def packs_page(self):
        for i, rarity in enumerate(PACK_RARITIES):
            rect = self.pack_rect(i)
            self.panel(rect, PAPER, COLORS[rarity])
            self.text(f"{rarity} Pack", rect.centerx, rect.top+28, 24, COLORS[rarity], True)
            self.sprite(self.pack_images[rarity],
                        pygame.Rect(rect.x+44, rect.y+48, rect.width-88, 112))
            self.text(f"Owned: {self.inventory[rarity]}", rect.centerx, rect.y+183, 20, center=True)
            self.button(pygame.Rect(rect.x+14, rect.bottom-57, rect.width-28, 43),
                        f"Open [{i+1}]", active=self.inventory[rarity] > 0)
        self.panel(pygame.Rect(22, 439, 955, 213), PAPER)
        self.text("Drop chances (%)", 39, 452, 24)
        xs = [282, 464, 646, 828]
        for i, rarity in enumerate(PACK_RARITIES):
            self.text(rarity, xs[i], 493, 18, COLORS[rarity], True)
        for row, rarity in enumerate(RARITIES):
            y = 518 + row*23
            self.text(rarity, 43, y-10, 16, COLORS[rarity])
            for col, pack in enumerate(PACK_RARITIES):
                self.text(f"{DROP_CHANCES[pack][row]:g}%", xs[col], y, 16, INK, True)

    def spin_panel(self):
        spin = self.spin
        finished = spin["elapsed"] >= 2.5
        fish = spin["display"]
        rarity = CREATURE_RARITY[fish]
        box = pygame.Rect(277, 130, 446, 445)
        self.panel(box, (255, 245, 185), COLORS[rarity])
        heading = "Opening " + spin["pack"] + " Pack..."
        if finished:
            heading = "You caught!"
        self.text(heading, WIDTH//2, 165, 28, center=True)
        self.panel(pygame.Rect(316, 198, 368, 242), WHITE, COLORS[rarity])
        self.sprite(self.images[fish], pygame.Rect(338, 211, 324, 178))
        self.text(fish, WIDTH//2, 405, 24, INK, True)
        self.text(rarity.upper(), WIDTH//2, 461, 24, COLORS[rarity], True)
        if finished:
            message = f"Duplicate! Owned: {self.collection[fish]}"
            if spin["new"]:
                message = "NEW DISCOVERY!"
            self.text(message, WIDTH//2, 494, 18, COLORS[rarity], True)
            self.button(pygame.Rect(365, 520, 270, 42), "Continue [SPACE]")
        else:
            pygame.draw.rect(self.screen, (210, 210, 210), (335, 535, 330, 12))
            progress = max(1, int(330 * spin["elapsed"] / 2.5))
            pygame.draw.rect(self.screen, COLORS[rarity], (335, 535, progress, 12))

    def scroll_collection(self, amount):
        max_scroll = self.collection_height - COLLECTION_AREA.height
        self.scroll += amount
        if self.scroll > max_scroll:
            self.scroll = max_scroll
        if self.scroll < 0:
            self.scroll = 0

    def collection_screen(self):
        self.screen.set_clip(COLLECTION_AREA)
        for i, fish in enumerate(self.collection):
            x = 22 + (i % 4) * 238
            y = 145 + (i // 4) * 129 - self.scroll
            if y + 120 < COLLECTION_AREA.top or y > COLLECTION_AREA.bottom:
                continue

            rect = pygame.Rect(x, y, 223, 120)
            rarity = CREATURE_RARITY[fish]
            owned = self.collection[fish]
            if owned > 0:
                self.panel(rect, WHITE, COLORS[rarity])
                self.sprite(self.images[fish], pygame.Rect(x+44, y+5, 135, 68))
                self.text(f"x{owned}", x+198, y+10, 14, center=True)
            else:
                self.panel(rect, (205, 205, 205), COLORS[rarity])
                self.text("?", rect.centerx, y+42, 44, MUTED, True)

            name = fish
            if owned == 0 and rarity == "Unknown":
                name = "???"
            self.text(name, rect.centerx, y+84, 18, INK, True)
            self.text(rarity, rect.centerx, y+106, 14, COLORS[rarity], True)
        self.screen.set_clip(None)

        visible_fraction = COLLECTION_AREA.height / self.collection_height
        bar_height = int(COLLECTION_AREA.height * visible_fraction)
        bar_y = COLLECTION_AREA.top + int(self.scroll * visible_fraction)
        pygame.draw.rect(self.screen, (190, 190, 190), (976, 145, 10, 530))
        pygame.draw.rect(self.screen, (85, 85, 85), (976, bar_y, 10, bar_height))

    def draw(self):
        self.screen.fill((225, 225, 225))
        self.header()
        match self.page:
            case "Fishing":
                self.fishing_page()
            case "Packs":
                self.packs_page()
            case "Collection":
                self.collection_screen()
        if self.spin and self.page == "Packs":
            self.spin_panel()
        if self.save_error:
            self.text("Warning: could not save progress. Check the game folder.", 500, 675,
                      16, (185, 39, 44), True)
        pygame.display.flip()

    def click(self, pos):
        if self.spin and self.page == "Packs":
            if self.spin["elapsed"] >= 2.5 and pygame.Rect(365, 520, 270, 42).collidepoint(pos):
                self.spin = None
            return
        for rect, page in self.tabs():
            if rect.collidepoint(pos):
                self.page = page
                return
        if self.page == "Fishing":
            if pygame.Rect(740, 283, 220, 46).collidepoint(pos):
                self.cast()
            elif pygame.Rect(740, 588, 220, 46).collidepoint(pos):
                self.page = "Packs"
        elif self.page == "Packs":
            for i, rarity in enumerate(PACK_RARITIES):
                rect = self.pack_rect(i)
                if pygame.Rect(rect.x+14, rect.bottom-57, rect.width-28, 43).collidepoint(pos):
                    self.start_spin(rarity)

    def key(self, key):
        if key == pygame.K_ESCAPE:
            self.running = False
            return
        if self.spin and self.page == "Packs":
            if self.spin["elapsed"] >= 2.5 and key in (pygame.K_SPACE, pygame.K_RETURN):
                self.spin = None
            return
        if key == pygame.K_f:
            self.page = "Fishing"
        elif key == pygame.K_p:
            self.page = "Packs"
        elif key == pygame.K_c:
            self.page = "Collection"
        elif key == pygame.K_SPACE:
            self.cast()
        elif self.page == "Packs" and pygame.K_1 <= key <= pygame.K_4:
            self.start_spin(PACK_RARITIES[key - pygame.K_1])
        elif self.page == "Collection" and key == pygame.K_UP:
            self.scroll_collection(-65)
        elif self.page == "Collection" and key == pygame.K_DOWN:
            self.scroll_collection(65)

    def run(self):
        while self.running:
            dt = self.clock.tick(60) / 1000
            dt = min(dt, 0.05)
            for event in pygame.event.get():
                match event.type:
                    case pygame.QUIT:
                        self.running = False
                    case pygame.KEYDOWN:
                        self.key(event.key)
                    case pygame.MOUSEBUTTONDOWN:
                        if event.button == 1:
                            self.click(event.pos)
                    case pygame.MOUSEWHEEL:
                        if self.page == "Collection":
                            self.scroll_collection(-event.y * 65)

            keys = pygame.key.get_pressed()
            steer = 0
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                steer -= 1
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                steer += 1

            self.update(dt, steer)
            self.draw()
        pygame.quit()


def main():
    game = Game()
    game.run()


if __name__ == "__main__":
    main()

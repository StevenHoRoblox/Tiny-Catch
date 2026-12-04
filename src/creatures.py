import random

PACK_RARITIES = ["Common", "Uncommon", "Rare", "Legendary"]
RARITIES = PACK_RARITIES + ["Exotic", "Unknown"]

PACK_WEIGHTS = [60, 25, 12, 3]

DROP_CHANCES = {
    "Common":    [75, 20,  5,    0, 0,   0],
    "Uncommon":  [40, 40, 18,    2, 0,   0],
    "Rare":      [15, 30, 40,   14, 1,   0],
    "Legendary": [ 0, 15, 35, 44.9, 5, 0.1],
}

CREATURES = {
    "Common": ["Sardine", "Anchovy", "Mackerel", "Herring", "Bluegill",
               "Yellow Perch", "Mullet", "Rainbow Trout"],
    "Uncommon": ["Clownfish", "Pufferfish", "Seahorse", "Blue Tang", "Yellow Tang",
                 "Butterflyfish", "Parrotfish", "Boxfish"],
    "Rare": ["Anglerfish", "Lionfish", "Moray Eel", "Triggerfish", "Red Snapper",
             "Monkfish", "Flying Fish", "Barracuda", "Leafy Seadragon",
             "Viperfish", "Barreleye", "Snailfish"],
    "Legendary": ["Whale Shark", "Oarfish", "Swordfish", "Great White Shark",
                  "Hammerhead Shark", "Manta Ray", "Ocean Sunfish", "Giant Grouper",
                  "Coelacanth", "Goblin Shark", "Frilled Shark", "Gulper Eel"],
    "Exotic": ["Megalodon", "Dunkleosteus", "Mosasaurus", "Plesiosaurus",
               "Kraken", "Leviathan", "The Bloop", "Sea Dragon"],
    "Unknown": ["Godzilla", "Cthulhu", "Siren"],
}
CREATURE_RARITY = {}
for rarity in RARITIES:
    for name in CREATURES[rarity]:
        CREATURE_RARITY[name] = rarity
COLORS = {
    "Common": (122, 132, 140), "Uncommon": (43, 151, 84),
    "Rare": (34, 113, 202), "Legendary": (186, 132, 16),
    "Exotic": (197, 56, 60), "Unknown": (128, 57, 174),
}

def filename(name):
    return name.lower().replace(" ", "_") + ".png"


def choose_rarity(rarities, chances):
    roll = random.randint(1, 1000)
    total = 0
    for i in range(len(rarities)):
        total += round(chances[i] * 10)
        if roll <= total:
            return rarities[i]
    return rarities[-1]


def random_pack():
    return choose_rarity(PACK_RARITIES, PACK_WEIGHTS)


def open_pack(rarity):
    fish_rarity = choose_rarity(RARITIES, DROP_CHANCES[rarity])
    return random.choice(CREATURES[fish_rarity])

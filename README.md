# Tiny Catch

## Demo

Demo Video: 

## Repository

https://github.com/StevenHoRoblox/Tiny-Catch

## Description

Tiny Catch is a 2D fishing and card collecting game made with Python and Pygame CE. Instead of fishing for regular fish, the player catches card packs and opens them to get a random creature. The goal is to collect all 51 creatures, which range from Common fish to prehistoric creatures and mythical sea monsters.

There are four types of card packs: Common, Uncommon, Rare, and Legendary. The rarer packs are less likely to spawn, move faster, and appear deeper in the water. Opening a better pack gives the player a higher chance of getting a rare creature. The two highest creature rarities, Exotic and Unknown, do not have their own packs.

I wanted to keep the visuals simple with flat colors and MS Paint-style drawings. The different rarity colors make it easier to tell the packs and creatures apart. The collection is shown on one scrollable page, and the game automatically saves the number of packs and creatures collected. This project relates to digital arts and media through 2D sprite art, animation, interface design, and interactive gameplay.

The main challenges were figuring out how to move the hook and detect collisions, set up different random chances, and keep track of the inventory between sessions. I used functions, dictionaries, loops, conditionals, file input and output, and the Pygame game loop. In the future, I would like to add more creatures, fishing locations, and improvements to the pack opening animation.

## Project files

- src/project.py — Main game program, including the fishing controls, pack opening, collection, drawing, and saving.
- src/creatures.py — Creature names, rarity colors, and random reward chances.
- assets/creatures/ — 51 individual PNG creature sprites.
- assets/packs/ — Four PNG card pack sprites.
- requirements.txt — The Pygame CE library needed to run the program.

The sprites are simple hand-drawn creatures done in Microsoft Paint

## How to run

Install Python 3.10 or later and open the repository folder in VS Code. In the terminal, run:

bash
python -m pip install -r requirements.txt
cd src
python project.py


## Controls

- **Left and Right arrows or A/D:** Move the hook.
- **Space:** Cast the hook.
- **F:** Fishing screen.
- **P:** Open the pack inventory (number keys 1–4 open the corresponding pack).
- **C:** See the collection, then use the mouse wheel or Up and Down arrows to scroll.
- **Space or Enter:** Continue after opening a pack.
- **Esc:** Exit the game.

Progress is saved automatically in save.json.

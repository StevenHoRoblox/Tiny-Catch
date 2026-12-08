# Tiny Catch

## Demo

Demo Video: 

## GitHub Repository

GitHub Repo: https://github.com/StevenHoRoblox/Tiny-Catch

## Description

Tiny Catch is a 2D fishing and card collecting game made using Python and Pygame. Instead of catching fish directly, the player moves a fishing hook around the water to catch card packs. These packs can then be opened to receive random creatures that are added to the player's collection. The main goal of the game is to discover all 51 creatures, ranging from ordinary fish to prehistoric creatures, mythical sea monsters, and cryptids.

There are four types of card packs: Common, Uncommon, Rare, and Legendary. Rarer packs appear less often, move faster, and are found deeper in the water, making them more difficult to catch. Each pack has different chances of giving the player a Common, Uncommon, Rare, Legendary, Exotic, or Unknown creature. The pack opening animation cycles through different creatures before revealing the reward. Players can also collect duplicates, and their progress is automatically saved so they can continue playing the next time they open the game.

## Design Considerations

I wanted Tiny Catch to have a simple and casual feel, similar to older 2D browser games. The visuals use flat colors, simple shapes, and MS Paint-style creature and card pack sprites. I chose different colors for each rarity so players can easily recognize which packs and creatures are more valuable. The collection is organized into one scrollable page, allowing players to see what they have discovered without switching between multiple menus. Undiscovered creatures are shown with question marks to give players something to work toward.

The game combines 2D sprite art, design, animation, and programming, which makes it relevant to digital arts and media. One of the main challenges was making the fishing hook interact with moving packs while keeping track of the different rarity chances and the player's collection. I used concepts from the course such as functions, conditionals, loops, lists, dictionaries, random numbers, file input and output, and the Pygame game loop.

## Project Files

- **src/project.py** contains the main game code. It handles the game window, fishing controls, pack movement and collisions, pack opening, collection interface, and saving and loading progress.
- **src/creatures.py** contains the creature names, rarity categories, colors, pack spawn chances, and functions used to randomly select rewards. Keeping this separate makes it easier to change the drop chances or add more creatures without editing the main game logic.
- **assets/creatures/** contains the 51 individual PNG creature sprites used in the pack opening and collection screens.
- **assets/packs/** contains the four PNG card pack sprites used in the fishing and pack inventory screens.
- **requirements.txt** lists Pygame CE, the external Python library needed to run the game.
- **play.bat** is an optional Windows launcher that installs the required library and starts the game.
- **save.json** is created when the game saves progress. It stores the number of unopened packs and collected creatures.
- **.gitignore** prevents local save files, the virtual environment, and Python cache files from being uploaded to GitHub.


## Future Improvements

If I had more time to work on Tiny Catch, I would like to add more fishing locations, creatures, and pack opening animations. Different locations could have their own selection of packs and creatures, giving players more reasons to explore. I would also like to add sound effects, improve the fishing animations, and adjust the rarity chances based on playtesting so that collecting the rarer creatures feels rewarding without becoming too repetitive.

## How to Run

Install Python 3.10 or later and open the repository folder in VS Code. In the terminal, run:

python -m pip install -r requirements.txt
cd src
python project.py

## Controls

- **Left and Right arrows or A/D:** Move the hook.
- **Space:** Cast the hook.
- **F:** Open the fishing screen.
- **P:** Open the pack inventory (number keys 1–4 open the corresponding pack).
- **C:** Open the collection, then use the mouse wheel or Up and Down arrows to scroll.
- **Space or Enter:** Continue after opening a pack.
- **Esc:** Exit the game.

Progress is saved automatically in save.json.

 ## References/Research
 - **Course materials (Chapters 1–8)** - Python variables, functions, conditions, loops, dictionaries, random numbers, file handling, image manipulation, and Pygame fundamentals.
- https://pyga.me/docs/ - Introduction to Pygame, game loops, window creation, and basic game development.
- https://pyga.me/docs/ref/rect.html - Collision detection between the fishing hook and card packs.
- https://pyga.me/docs/ref/event.html - Keyboard controls, mouse clicks, and collection scrolling.
- https://pyga.me/docs/ref/image.html - Loading creature and card pack images.
- https://pyga.me/docs/ref/transform.html - Resizing creature and card pack sprites.
- https://pyga.me/docs/ref/surface.html - Displaying images and graphical elements.
- https://pyga.me/docs/ref/time.html - Controlling movement, frame rates, and animation timing.
- https://pyga.me/docs/ref/draw.html - Drawing shapes, buttons, backgrounds, and interface elements.
- https://docs.python.org/3/tutorial/ - Python fundamentals, including functions, loops, conditionals, lists, and dictionaries.
- https://docs.python.org/3/library/random.html - Randomizing card pack spawns and creature rarity chances.
- https://docs.python.org/3/library/json.html - Saving and loading player inventory and collection progress.
- https://www.youtube.com/watch?v=AY9MnQ4x3zk - Clear Code's beginner Pygame tutorial covering game development, movement, collision detection, and animations.

import json
import random
import os

import pygame

def main():
    pygame.init()
    screen = pygame.display.set_mode((1000, 690))
    pygame.display.set_caption("Tiny Catch")

    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((225, 225, 225))
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()

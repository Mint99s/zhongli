#!/usr/bin/env python
# -*- coding: utf-8 -*-

import pygame
import sys
from game.settings import *
from game.game_states import MenuState, PlayingState, DeathState, VictoryState
from game.generate_assets import generate_assets

def main():
    pygame.init()
    
    generate_assets()
    
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("重力反转平台跳跃游戏")
    clock = pygame.time.Clock()
    
    states = {
        "menu": MenuState(screen),
        "playing": PlayingState(screen),
        "death": DeathState(screen),
        "victory": VictoryState(screen)
    }
    
    current_state = "menu"
    running = True
    
    while running:
        state = states[current_state]
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            new_state = state.handle_event(event)
            
            if new_state == "quit":
                running = False
            elif new_state == "restart":
                states["playing"] = PlayingState(screen)
                current_state = "playing"
            elif new_state in states:
                current_state = new_state
        
        update_result = state.update()
        if update_result == "death":
            current_state = "death"
        elif update_result == "victory":
            current_state = "victory"
        
        state.draw()
        pygame.display.flip()
        
        clock.tick(FPS)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()

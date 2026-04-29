#!/usr/bin/env python
# -*- coding: utf-8 -*-

import pygame
import os
from .settings import *

def generate_assets():
    pygame.init()
    
    if not os.path.exists(ASSETS_DIR):
        os.makedirs(ASSETS_DIR)
    
    generate_player()
    generate_platforms()
    generate_spikes()
    generate_key()
    generate_door()
    generate_backgrounds()
    generate_gravity_switch()
    
    print("素材生成完成！")

def generate_player():
    surface = pygame.Surface((PLAYER_WIDTH, PLAYER_HEIGHT), pygame.SRCALPHA)
    pygame.draw.rect(surface, BLUE, (0, 0, PLAYER_WIDTH, PLAYER_HEIGHT), border_radius=5)
    pygame.draw.circle(surface, WHITE, (15, 15), 5)
    pygame.draw.circle(surface, WHITE, (25, 15), 5)
    pygame.draw.circle(surface, BLACK, (15, 15), 2)
    pygame.draw.circle(surface, BLACK, (25, 15), 2)
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "player.png"))

def generate_platforms():
    surface = pygame.Surface((200, PLATFORM_HEIGHT), pygame.SRCALPHA)
    pygame.draw.rect(surface, BROWN, (0, 0, 200, PLATFORM_HEIGHT), border_radius=3)
    pygame.draw.rect(surface, (101, 67, 33), (0, 0, 200, 5), border_radius=3)
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "platform_normal.png"))
    
    surface = pygame.Surface((150, PLATFORM_HEIGHT), pygame.SRCALPHA)
    pygame.draw.rect(surface, PURPLE, (0, 0, 150, PLATFORM_HEIGHT), border_radius=3)
    pygame.draw.rect(surface, (75, 0, 130), (0, 0, 150, 5), border_radius=3)
    pygame.draw.rect(surface, YELLOW, (10, 8, 30, 4), border_radius=2)
    pygame.draw.rect(surface, YELLOW, (110, 8, 30, 4), border_radius=2)
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "platform_moving.png"))

def generate_spikes():
    surface = pygame.Surface((SPIKE_WIDTH * 3, SPIKE_HEIGHT), pygame.SRCALPHA)
    for i in range(3):
        pygame.draw.polygon(surface, RED, [
            (i * SPIKE_WIDTH + SPIKE_WIDTH // 2, 0),
            (i * SPIKE_WIDTH, SPIKE_HEIGHT),
            (i * SPIKE_WIDTH + SPIKE_WIDTH, SPIKE_HEIGHT)
        ])
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "spikes.png"))
    
    surface = pygame.Surface((SPIKE_WIDTH * 3, SPIKE_HEIGHT), pygame.SRCALPHA)
    for i in range(3):
        pygame.draw.polygon(surface, RED, [
            (i * SPIKE_WIDTH + SPIKE_WIDTH // 2, SPIKE_HEIGHT),
            (i * SPIKE_WIDTH, 0),
            (i * SPIKE_WIDTH + SPIKE_WIDTH, 0)
        ])
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "spikes_inverted.png"))

def generate_key():
    surface = pygame.Surface((KEY_SIZE, KEY_SIZE), pygame.SRCALPHA)
    pygame.draw.circle(surface, YELLOW, (10, 15), 8)
    pygame.draw.rect(surface, YELLOW, (8, 15, 20, 6), border_radius=2)
    pygame.draw.rect(surface, YELLOW, (20, 10, 6, 15), border_radius=2)
    pygame.draw.rect(surface, YELLOW, (20, 20, 6, 15), border_radius=2)
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "key.png"))

def generate_door():
    surface = pygame.Surface((DOOR_WIDTH, DOOR_HEIGHT), pygame.SRCALPHA)
    pygame.draw.rect(surface, DARK_GRAY, (0, 0, DOOR_WIDTH, DOOR_HEIGHT), border_radius=3)
    pygame.draw.rect(surface, BLACK, (5, 5, DOOR_WIDTH - 10, DOOR_HEIGHT - 10), border_radius=3)
    pygame.draw.rect(surface, GRAY, (10, 10, DOOR_WIDTH - 20, DOOR_HEIGHT - 20), border_radius=3)
    pygame.draw.circle(surface, YELLOW, (DOOR_WIDTH - 15, DOOR_HEIGHT // 2), 5)
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "door_locked.png"))
    
    surface = pygame.Surface((DOOR_WIDTH, DOOR_HEIGHT), pygame.SRCALPHA)
    pygame.draw.rect(surface, GREEN, (0, 0, DOOR_WIDTH, DOOR_HEIGHT), border_radius=3)
    pygame.draw.rect(surface, (34, 139, 34), (5, 5, DOOR_WIDTH - 10, DOOR_HEIGHT - 10), border_radius=3)
    pygame.draw.rect(surface, (50, 205, 50), (10, 10, DOOR_WIDTH - 20, DOOR_HEIGHT - 20), border_radius=3)
    pygame.draw.circle(surface, YELLOW, (DOOR_WIDTH - 15, DOOR_HEIGHT // 2), 5)
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "door_unlocked.png"))

def generate_backgrounds():
    surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    surface.fill(LIGHT_BLUE)
    for i in range(5):
        x = i * 180 + 50
        y = 100 + i * 20
        pygame.draw.circle(surface, WHITE, (x, y), 30)
        pygame.draw.circle(surface, WHITE, (x + 30, y), 35)
        pygame.draw.circle(surface, WHITE, (x + 60, y), 30)
        pygame.draw.circle(surface, WHITE, (x + 15, y - 20), 25)
        pygame.draw.circle(surface, WHITE, (x + 45, y - 20), 25)
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "background_normal.png"))
    
    surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    surface.fill(DARK_GRAY)
    for i in range(20):
        x = i * 50 + 10
        y = 500 - i * 10
        pygame.draw.circle(surface, WHITE, (x, y), 2)
        pygame.draw.circle(surface, WHITE, (x + 20, y - 50), 1)
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "background_inverted.png"))

def generate_gravity_switch():
    surface = pygame.Surface((40, 40), pygame.SRCALPHA)
    pygame.draw.rect(surface, PURPLE, (0, 0, 40, 40), border_radius=5)
    pygame.draw.polygon(surface, WHITE, [(20, 30), (10, 10), (30, 10)])
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "gravity_switch_down.png"))
    
    surface = pygame.Surface((40, 40), pygame.SRCALPHA)
    pygame.draw.rect(surface, PURPLE, (0, 0, 40, 40), border_radius=5)
    pygame.draw.polygon(surface, WHITE, [(20, 10), (10, 30), (30, 30)])
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "gravity_switch_up.png"))

if __name__ == "__main__":
    generate_assets()

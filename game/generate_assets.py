#!/usr/bin/env python
# -*- coding: utf-8 -*-

import pygame
import os
import random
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
    generate_coin()
    generate_spring()
    generate_portal()
    generate_particles()
    
    print("素材生成完成！")

def generate_player():
    surface = pygame.Surface((PLAYER_WIDTH, PLAYER_HEIGHT), pygame.SRCALPHA)
    
    pygame.draw.ellipse(surface, BLUE, (5, 10, 30, 25))
    pygame.draw.circle(surface, BLUE, (20, 10), 12)
    
    pygame.draw.circle(surface, WHITE, (14, 8), 4)
    pygame.draw.circle(surface, WHITE, (26, 8), 4)
    pygame.draw.circle(surface, BLACK, (15, 8), 2)
    pygame.draw.circle(surface, BLACK, (27, 8), 2)
    
    pygame.draw.arc(surface, BLACK, (12, 14, 16, 8), 3.14, 0, 2)
    
    pygame.draw.rect(surface, DARK_BLUE, (8, 32, 8, 8), border_radius=2)
    pygame.draw.rect(surface, DARK_BLUE, (24, 32, 8, 8), border_radius=2)
    
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "player.png"))

def generate_platforms():
    surface = pygame.Surface((200, PLATFORM_HEIGHT), pygame.SRCALPHA)
    
    pygame.draw.rect(surface, (139, 90, 43), (0, 0, 200, PLATFORM_HEIGHT), border_radius=3)
    pygame.draw.rect(surface, (160, 120, 60), (2, 2, 196, 4), border_radius=2)
    pygame.draw.rect(surface, (101, 67, 33), (0, PLATFORM_HEIGHT - 5, 200, 5), border_radius=3)
    
    pygame.draw.rect(surface, (80, 50, 20), (10, 8, 30, 4))
    pygame.draw.rect(surface, (80, 50, 20), (60, 8, 30, 4))
    pygame.draw.rect(surface, (80, 50, 20), (110, 8, 30, 4))
    pygame.draw.rect(surface, (80, 50, 20), (160, 8, 30, 4))
    
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "platform_normal.png"))
    
    surface = pygame.Surface((150, PLATFORM_HEIGHT), pygame.SRCALPHA)
    
    pygame.draw.rect(surface, PURPLE, (0, 0, 150, PLATFORM_HEIGHT), border_radius=3)
    pygame.draw.rect(surface, LIGHT_PURPLE, (2, 2, 146, 4), border_radius=2)
    pygame.draw.rect(surface, DEEP_PURPLE, (0, PLATFORM_HEIGHT - 5, 150, 5), border_radius=3)
    
    pygame.draw.polygon(surface, YELLOW, [(25, 10), (20, 16), (30, 16)])
    pygame.draw.polygon(surface, YELLOW, [(125, 10), (120, 16), (130, 16)])
    pygame.draw.polygon(surface, CYAN, [(75, 10), (70, 16), (80, 16)])
    
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "platform_moving.png"))
    
    surface = pygame.Surface((100, PLATFORM_HEIGHT), pygame.SRCALPHA)
    pygame.draw.rect(surface, TEAL, (0, 0, 100, PLATFORM_HEIGHT), border_radius=3)
    pygame.draw.rect(surface, CYAN, (2, 2, 96, 4), border_radius=2)
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "platform_small.png"))

def generate_spikes():
    surface = pygame.Surface((SPIKE_WIDTH * 3, SPIKE_HEIGHT), pygame.SRCALPHA)
    for i in range(3):
        base_x = i * SPIKE_WIDTH
        pygame.draw.polygon(surface, (200, 0, 0), [
            (base_x + SPIKE_WIDTH // 2, 2),
            (base_x + 3, SPIKE_HEIGHT),
            (base_x + SPIKE_WIDTH - 3, SPIKE_HEIGHT)
        ])
        pygame.draw.polygon(surface, (255, 50, 50), [
            (base_x + SPIKE_WIDTH // 2, 5),
            (base_x + 8, SPIKE_HEIGHT - 5),
            (base_x + SPIKE_WIDTH - 8, SPIKE_HEIGHT - 5)
        ])
        pygame.draw.line(surface, (255, 100, 100), 
                        (base_x + SPIKE_WIDTH // 2, 8),
                        (base_x + SPIKE_WIDTH // 2, SPIKE_HEIGHT - 8), 2)
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "spikes.png"))
    
    surface = pygame.Surface((SPIKE_WIDTH * 3, SPIKE_HEIGHT), pygame.SRCALPHA)
    for i in range(3):
        base_x = i * SPIKE_WIDTH
        pygame.draw.polygon(surface, (200, 0, 0), [
            (base_x + SPIKE_WIDTH // 2, SPIKE_HEIGHT - 2),
            (base_x + 3, 0),
            (base_x + SPIKE_WIDTH - 3, 0)
        ])
        pygame.draw.polygon(surface, (255, 50, 50), [
            (base_x + SPIKE_WIDTH // 2, SPIKE_HEIGHT - 5),
            (base_x + 8, 5),
            (base_x + SPIKE_WIDTH - 8, 5)
        ])
        pygame.draw.line(surface, (255, 100, 100), 
                        (base_x + SPIKE_WIDTH // 2, SPIKE_HEIGHT - 8),
                        (base_x + SPIKE_WIDTH // 2, 8), 2)
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "spikes_inverted.png"))

def generate_key():
    surface = pygame.Surface((KEY_SIZE, KEY_SIZE), pygame.SRCALPHA)
    
    pygame.draw.circle(surface, GOLD, (10, 12), 10)
    pygame.draw.circle(surface, BLACK, (10, 12), 6)
    pygame.draw.circle(surface, GOLD, (10, 12), 4)
    
    pygame.draw.rect(surface, GOLD, (8, 10, 20, 8), border_radius=2)
    
    pygame.draw.rect(surface, GOLD, (22, 6, 8, 6), border_radius=1)
    pygame.draw.rect(surface, GOLD, (22, 16, 8, 6), border_radius=1)
    pygame.draw.rect(surface, GOLD, (18, 10, 6, 4), border_radius=1)
    
    pygame.draw.circle(surface, (255, 255, 200), (6, 8), 2)
    
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "key.png"))

def generate_door():
    surface = pygame.Surface((DOOR_WIDTH, DOOR_HEIGHT), pygame.SRCALPHA)
    
    pygame.draw.rect(surface, (80, 80, 80), (0, 0, DOOR_WIDTH, DOOR_HEIGHT), border_radius=5)
    
    pygame.draw.rect(surface, (60, 60, 60), (5, 5, DOOR_WIDTH - 10, DOOR_HEIGHT - 10), border_radius=3)
    pygame.draw.rect(surface, (100, 100, 100), (8, 8, DOOR_WIDTH - 16, DOOR_HEIGHT - 16), border_radius=3)
    
    pygame.draw.rect(surface, BLACK, (12, 15, DOOR_WIDTH - 24, DOOR_HEIGHT - 24), border_radius=2)
    pygame.draw.rect(surface, (150, 150, 150), (15, 18, DOOR_WIDTH - 30, DOOR_HEIGHT - 30), border_radius=2)
    
    pygame.draw.rect(surface, BLACK, (20, 25, 10, 15))
    pygame.draw.circle(surface, BLACK, (25, 45), 8)
    pygame.draw.circle(surface, GRAY, (25, 45), 4)
    
    pygame.draw.circle(surface, RED, (DOOR_WIDTH - 15, 20), 5)
    
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "door_locked.png"))
    
    surface = pygame.Surface((DOOR_WIDTH, DOOR_HEIGHT), pygame.SRCALPHA)
    
    pygame.draw.rect(surface, (34, 139, 34), (0, 0, DOOR_WIDTH, DOOR_HEIGHT), border_radius=5)
    
    pygame.draw.rect(surface, (50, 180, 50), (5, 5, DOOR_WIDTH - 10, DOOR_HEIGHT - 10), border_radius=3)
    pygame.draw.rect(surface, (80, 220, 80), (8, 8, DOOR_WIDTH - 16, DOOR_HEIGHT - 16), border_radius=3)
    
    pygame.draw.rect(surface, (100, 255, 100), (12, 15, DOOR_WIDTH - 24, DOOR_HEIGHT - 24), border_radius=2)
    
    pygame.draw.rect(surface, (34, 100, 34), (20, 25, 10, 15))
    pygame.draw.circle(surface, (34, 100, 34), (25, 45), 8)
    pygame.draw.circle(surface, GREEN, (25, 45), 4)
    
    pygame.draw.circle(surface, GREEN, (DOOR_WIDTH - 15, 20), 5)
    
    pygame.draw.polygon(surface, WHITE, [(30, 35), (25, 42), (35, 42)])
    pygame.draw.rect(surface, WHITE, (28, 42, 4, 8))
    
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "door_unlocked.png"))

def generate_backgrounds():
    surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    
    for y in range(SCREEN_HEIGHT):
        t = y / SCREEN_HEIGHT
        r = int(135 * (1 - t) + 20 * t)
        g = int(206 * (1 - t) + 20 * t)
        b = int(250 * (1 - t) + 80 * t)
        pygame.draw.line(surface, (r, g, b), (0, y), (SCREEN_WIDTH, y))
    
    for i in range(6):
        x = i * 150 + 30
        y = 80 + i * 15
        for j in range(5):
            offset_x = j * 25 + random.randint(-5, 5)
            offset_y = random.randint(-5, 5)
            size = 25 + random.randint(-5, 5)
            pygame.draw.circle(surface, WHITE, (x + offset_x, y + offset_y), size)
            pygame.draw.circle(surface, (240, 245, 255), (x + offset_x, y + offset_y), size - 5)
    
    for i in range(30):
        x = random.randint(0, SCREEN_WIDTH)
        y = random.randint(0, SCREEN_HEIGHT // 2)
        size = random.randint(1, 3)
        pygame.draw.circle(surface, YELLOW, (x, y), size)
    
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "background_normal.png"))
    
    surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    
    for y in range(SCREEN_HEIGHT):
        t = y / SCREEN_HEIGHT
        r = int(20 * (1 - t) + 10 * t)
        g = int(20 * (1 - t) + 10 * t)
        b = int(60 * (1 - t) + 40 * t)
        pygame.draw.line(surface, (r, g, b), (0, y), (SCREEN_WIDTH, y))
    
    for i in range(60):
        x = random.randint(0, SCREEN_WIDTH)
        y = random.randint(0, SCREEN_HEIGHT)
        size = random.randint(1, 4)
        brightness = random.randint(150, 255)
        pygame.draw.circle(surface, (brightness, brightness, brightness), (x, y), size)
        if size > 2:
            pygame.draw.circle(surface, (255, 255, 200), (x, y), 1)
    
    for i in range(5):
        x = i * 180 + 50
        y = 100 + i * 20
        size = 15 + i * 5
        pygame.draw.circle(surface, PURPLE, (x, y), size, 2)
        pygame.draw.circle(surface, (180, 100, 255), (x, y), size - 3, 1)
    
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "background_inverted.png"))

def generate_gravity_switch():
    surface = pygame.Surface((40, 40), pygame.SRCALPHA)
    
    pygame.draw.rect(surface, DEEP_PURPLE, (0, 0, 40, 40), border_radius=8)
    pygame.draw.rect(surface, PURPLE, (3, 3, 34, 34), border_radius=6)
    pygame.draw.rect(surface, LIGHT_PURPLE, (6, 6, 28, 28), border_radius=5)
    
    pygame.draw.polygon(surface, WHITE, [(20, 30), (12, 12), (28, 12)])
    pygame.draw.polygon(surface, CYAN, [(20, 26), (15, 16), (25, 16)])
    
    pygame.draw.circle(surface, (200, 150, 255), (10, 10), 3)
    pygame.draw.circle(surface, (200, 150, 255), (30, 10), 3)
    
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "gravity_switch_down.png"))
    
    surface = pygame.Surface((40, 40), pygame.SRCALPHA)
    
    pygame.draw.rect(surface, DEEP_PURPLE, (0, 0, 40, 40), border_radius=8)
    pygame.draw.rect(surface, PURPLE, (3, 3, 34, 34), border_radius=6)
    pygame.draw.rect(surface, LIGHT_PURPLE, (6, 6, 28, 28), border_radius=5)
    
    pygame.draw.polygon(surface, WHITE, [(20, 10), (12, 28), (28, 28)])
    pygame.draw.polygon(surface, CYAN, [(20, 14), (15, 24), (25, 24)])
    
    pygame.draw.circle(surface, (200, 150, 255), (10, 30), 3)
    pygame.draw.circle(surface, (200, 150, 255), (30, 30), 3)
    
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "gravity_switch_up.png"))

def generate_coin():
    surface = pygame.Surface((COIN_SIZE, COIN_SIZE), pygame.SRCALPHA)
    
    pygame.draw.circle(surface, GOLD, (COIN_SIZE // 2, COIN_SIZE // 2), COIN_SIZE // 2)
    pygame.draw.circle(surface, (255, 200, 50), (COIN_SIZE // 2, COIN_SIZE // 2), COIN_SIZE // 2 - 3)
    pygame.draw.circle(surface, (255, 230, 100), (COIN_SIZE // 2, COIN_SIZE // 2), COIN_SIZE // 2 - 6)
    
    font = pygame.font.Font(None, 20)
    text = font.render("$", True, (200, 150, 0))
    text_rect = text.get_rect(center=(COIN_SIZE // 2, COIN_SIZE // 2))
    surface.blit(text, text_rect)
    
    pygame.draw.circle(surface, (255, 255, 200), (COIN_SIZE // 3, COIN_SIZE // 3), 3)
    
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "coin.png"))
    
    surface = pygame.Surface((COIN_SIZE, COIN_SIZE), pygame.SRCALPHA)
    
    pygame.draw.circle(surface, CYAN, (COIN_SIZE // 2, COIN_SIZE // 2), COIN_SIZE // 2)
    pygame.draw.circle(surface, (100, 220, 255), (COIN_SIZE // 2, COIN_SIZE // 2), COIN_SIZE // 2 - 3)
    pygame.draw.circle(surface, (150, 240, 255), (COIN_SIZE // 2, COIN_SIZE // 2), COIN_SIZE // 2 - 6)
    
    pygame.draw.circle(surface, WHITE, (COIN_SIZE // 2, COIN_SIZE // 2), 4)
    
    pygame.draw.circle(surface, (200, 255, 255), (COIN_SIZE // 3, COIN_SIZE // 3), 2)
    
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "gem.png"))

def generate_spring():
    surface = pygame.Surface((SPRING_WIDTH, SPRING_HEIGHT), pygame.SRCALPHA)
    
    pygame.draw.rect(surface, DARK_GRAY, (0, 25, SPRING_WIDTH, 5), border_radius=2)
    
    for i in range(4):
        y = 20 - i * 5
        pygame.draw.rect(surface, ORANGE, (5, y, 30, 4), border_radius=2)
        pygame.draw.rect(surface, (255, 200, 100), (5, y, 30, 2), border_radius=1)
    
    pygame.draw.rect(surface, RED, (3, 5, 34, 6), border_radius=3)
    pygame.draw.rect(surface, (255, 100, 100), (5, 5, 30, 3), border_radius=2)
    
    pygame.draw.polygon(surface, WHITE, [(20, 12), (15, 8), (25, 8)])
    
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "spring.png"))
    
    surface = pygame.Surface((SPRING_WIDTH, SPRING_HEIGHT), pygame.SRCALPHA)
    
    pygame.draw.rect(surface, DARK_GRAY, (0, 0, SPRING_WIDTH, 5), border_radius=2)
    
    for i in range(4):
        y = 5 + i * 5
        pygame.draw.rect(surface, ORANGE, (5, y, 30, 4), border_radius=2)
        pygame.draw.rect(surface, (255, 200, 100), (5, y, 30, 2), border_radius=1)
    
    pygame.draw.rect(surface, RED, (3, 19, 34, 6), border_radius=3)
    pygame.draw.rect(surface, (255, 100, 100), (5, 19, 30, 3), border_radius=2)
    
    pygame.draw.polygon(surface, WHITE, [(20, 18), (15, 22), (25, 22)])
    
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "spring_inverted.png"))

def generate_portal():
    surface = pygame.Surface((PORTAL_WIDTH, PORTAL_HEIGHT), pygame.SRCALPHA)
    
    pygame.draw.ellipse(surface, DEEP_PURPLE, (0, 0, PORTAL_WIDTH, PORTAL_HEIGHT))
    pygame.draw.ellipse(surface, PURPLE, (5, 5, PORTAL_WIDTH - 10, PORTAL_HEIGHT - 10))
    pygame.draw.ellipse(surface, LIGHT_PURPLE, (10, 10, PORTAL_WIDTH - 20, PORTAL_HEIGHT - 20))
    pygame.draw.ellipse(surface, MAGENTA, (15, 15, PORTAL_WIDTH - 30, PORTAL_HEIGHT - 30))
    
    for i in range(4):
        angle = i * 1.57
        pygame.draw.arc(surface, WHITE, (18, 18, PORTAL_WIDTH - 36, PORTAL_HEIGHT - 36), 
                       angle, angle + 0.5, 2)
    
    pygame.draw.circle(surface, WHITE, (PORTAL_WIDTH // 2, PORTAL_HEIGHT // 2), 8)
    pygame.draw.circle(surface, CYAN, (PORTAL_WIDTH // 2, PORTAL_HEIGHT // 2), 5)
    
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "portal_purple.png"))
    
    surface = pygame.Surface((PORTAL_WIDTH, PORTAL_HEIGHT), pygame.SRCALPHA)
    
    pygame.draw.ellipse(surface, TEAL, (0, 0, PORTAL_WIDTH, PORTAL_HEIGHT))
    pygame.draw.ellipse(surface, CYAN, (5, 5, PORTAL_WIDTH - 10, PORTAL_HEIGHT - 10))
    pygame.draw.ellipse(surface, (100, 220, 255), (10, 10, PORTAL_WIDTH - 20, PORTAL_HEIGHT - 20))
    pygame.draw.ellipse(surface, SKY_BLUE, (15, 15, PORTAL_WIDTH - 30, PORTAL_HEIGHT - 30))
    
    for i in range(4):
        angle = i * 1.57 + 0.78
        pygame.draw.arc(surface, WHITE, (18, 18, PORTAL_WIDTH - 36, PORTAL_HEIGHT - 36), 
                       angle, angle + 0.5, 2)
    
    pygame.draw.circle(surface, WHITE, (PORTAL_WIDTH // 2, PORTAL_HEIGHT // 2), 8)
    pygame.draw.circle(surface, LIGHT_BLUE, (PORTAL_WIDTH // 2, PORTAL_HEIGHT // 2), 5)
    
    pygame.image.save(surface, os.path.join(ASSETS_DIR, "portal_blue.png"))

def generate_particles():
    colors = [RED, GREEN, BLUE, YELLOW, GOLD, PURPLE, CYAN, ORANGE, PINK]
    
    for i, color in enumerate(colors):
        surface = pygame.Surface((8, 8), pygame.SRCALPHA)
        pygame.draw.circle(surface, color, (4, 4), 4)
        pygame.draw.circle(surface, WHITE, (4, 4), 2)
        pygame.image.save(surface, os.path.join(ASSETS_DIR, f"particle_{i}.png"))

if __name__ == "__main__":
    generate_assets()

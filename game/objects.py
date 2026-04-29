#!/usr/bin/env python
# -*- coding: utf-8 -*-

import pygame
from .settings import *

class Spike(pygame.sprite.Sprite):
    def __init__(self, x, y, inverted=False):
        super().__init__()
        self.image = pygame.Surface((SPIKE_WIDTH * 3, SPIKE_HEIGHT), pygame.SRCALPHA)
        if inverted:
            for i in range(3):
                pygame.draw.polygon(self.image, RED, [
                    (i * SPIKE_WIDTH + SPIKE_WIDTH // 2, SPIKE_HEIGHT),
                    (i * SPIKE_WIDTH, 0),
                    (i * SPIKE_WIDTH + SPIKE_WIDTH, 0)
                ])
            try:
                self.image = pygame.image.load(ASSETS_DIR + "spikes_inverted.png").convert_alpha()
            except:
                pass
        else:
            for i in range(3):
                pygame.draw.polygon(self.image, RED, [
                    (i * SPIKE_WIDTH + SPIKE_WIDTH // 2, 0),
                    (i * SPIKE_WIDTH, SPIKE_HEIGHT),
                    (i * SPIKE_WIDTH + SPIKE_WIDTH, SPIKE_HEIGHT)
                ])
            try:
                self.image = pygame.image.load(ASSETS_DIR + "spikes.png").convert_alpha()
            except:
                pass
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.inverted = inverted

class Key(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((KEY_SIZE, KEY_SIZE), pygame.SRCALPHA)
        pygame.draw.circle(self.image, YELLOW, (10, 15), 8)
        pygame.draw.rect(self.image, YELLOW, (8, 15, 20, 6), border_radius=2)
        pygame.draw.rect(self.image, YELLOW, (20, 10, 6, 15), border_radius=2)
        pygame.draw.rect(self.image, YELLOW, (20, 20, 6, 15), border_radius=2)
        try:
            self.image = pygame.image.load(ASSETS_DIR + "key.png").convert_alpha()
        except:
            pass
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.collected = False
    
    def update(self):
        if self.collected:
            self.kill()

class Door(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.locked_image = pygame.Surface((DOOR_WIDTH, DOOR_HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(self.locked_image, DARK_GRAY, (0, 0, DOOR_WIDTH, DOOR_HEIGHT), border_radius=3)
        pygame.draw.rect(self.locked_image, BLACK, (5, 5, DOOR_WIDTH - 10, DOOR_HEIGHT - 10), border_radius=3)
        pygame.draw.rect(self.locked_image, GRAY, (10, 10, DOOR_WIDTH - 20, DOOR_HEIGHT - 20), border_radius=3)
        pygame.draw.circle(self.locked_image, YELLOW, (DOOR_WIDTH - 15, DOOR_HEIGHT // 2), 5)
        
        self.unlocked_image = pygame.Surface((DOOR_WIDTH, DOOR_HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(self.unlocked_image, GREEN, (0, 0, DOOR_WIDTH, DOOR_HEIGHT), border_radius=3)
        pygame.draw.rect(self.unlocked_image, (34, 139, 34), (5, 5, DOOR_WIDTH - 10, DOOR_HEIGHT - 10), border_radius=3)
        pygame.draw.rect(self.unlocked_image, (50, 205, 50), (10, 10, DOOR_WIDTH - 20, DOOR_HEIGHT - 20), border_radius=3)
        pygame.draw.circle(self.unlocked_image, YELLOW, (DOOR_WIDTH - 15, DOOR_HEIGHT // 2), 5)
        
        try:
            self.locked_image = pygame.image.load(ASSETS_DIR + "door_locked.png").convert_alpha()
            self.unlocked_image = pygame.image.load(ASSETS_DIR + "door_unlocked.png").convert_alpha()
        except:
            pass
        
        self.image = self.locked_image
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.unlocked = False
    
    def update(self):
        if self.unlocked:
            self.image = self.unlocked_image
        else:
            self.image = self.locked_image

class GravitySwitch(pygame.sprite.Sprite):
    def __init__(self, x, y, direction="down"):
        super().__init__()
        self.direction = direction
        self.triggered = False
        
        if direction == "down":
            self.image = pygame.Surface((40, 40), pygame.SRCALPHA)
            pygame.draw.rect(self.image, PURPLE, (0, 0, 40, 40), border_radius=5)
            pygame.draw.polygon(self.image, WHITE, [(20, 30), (10, 10), (30, 10)])
            try:
                self.image = pygame.image.load(ASSETS_DIR + "gravity_switch_down.png").convert_alpha()
            except:
                pass
        else:
            self.image = pygame.Surface((40, 40), pygame.SRCALPHA)
            pygame.draw.rect(self.image, PURPLE, (0, 0, 40, 40), border_radius=5)
            pygame.draw.polygon(self.image, WHITE, [(20, 10), (10, 30), (30, 30)])
            try:
                self.image = pygame.image.load(ASSETS_DIR + "gravity_switch_up.png").convert_alpha()
            except:
                pass
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

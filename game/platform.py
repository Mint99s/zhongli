#!/usr/bin/env python
# -*- coding: utf-8 -*-

import pygame
from .settings import *

class Platform(pygame.sprite.Sprite):
    def __init__(self, x, y, width=200, height=PLATFORM_HEIGHT):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.image.fill(BROWN)
        try:
            self.image = pygame.image.load(ASSETS_DIR + "platform_normal.png").convert_alpha()
            if width != 200:
                self.image = pygame.transform.scale(self.image, (width, height))
        except:
            pass
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

class MovingPlatform(Platform):
    def __init__(self, x, y, width=150, height=PLATFORM_HEIGHT, move_x=0, move_y=100, speed=MOVING_PLATFORM_SPEED):
        super().__init__(x, y, width, height)
        try:
            self.image = pygame.image.load(ASSETS_DIR + "platform_moving.png").convert_alpha()
            if width != 150:
                self.image = pygame.transform.scale(self.image, (width, height))
        except:
            self.image.fill(PURPLE)
        
        self.start_x = x
        self.start_y = y
        self.move_x = move_x
        self.move_y = move_y
        self.speed = speed
        self.direction = 1
        self.moving_horizontal = move_x > 0
        self.moving_vertical = move_y > 0

    def update(self):
        if self.moving_horizontal:
            self.rect.x += self.speed * self.direction
            if self.rect.x >= self.start_x + self.move_x or self.rect.x <= self.start_x:
                self.direction *= -1
        
        if self.moving_vertical:
            self.rect.y += self.speed * self.direction
            if self.rect.y >= self.start_y + self.move_y or self.rect.y <= self.start_y:
                self.direction *= -1

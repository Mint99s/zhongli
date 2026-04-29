#!/usr/bin/env python
# -*- coding: utf-8 -*-

import pygame
from .settings import *

class AnimatedSprite(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.animation_frame = 0
        self.animation_timer = 0
        self.animation_speed = 10

    def update_animation(self):
        self.animation_timer += 1
        if self.animation_timer >= self.animation_speed:
            self.animation_timer = 0
            self.animation_frame = (self.animation_frame + 1) % 4

class Spike(AnimatedSprite):
    def __init__(self, x, y, inverted=False):
        super().__init__()
        self.inverted = inverted
        self.image = pygame.Surface((SPIKE_WIDTH * 3, SPIKE_HEIGHT), pygame.SRCALPHA)
        if inverted:
            try:
                self.image = pygame.image.load(ASSETS_DIR + "spikes_inverted.png").convert_alpha()
            except:
                for i in range(3):
                    pygame.draw.polygon(self.image, RED, [
                        (i * SPIKE_WIDTH + SPIKE_WIDTH // 2, SPIKE_HEIGHT),
                        (i * SPIKE_WIDTH, 0),
                        (i * SPIKE_WIDTH + SPIKE_WIDTH, 0)
                    ])
        else:
            try:
                self.image = pygame.image.load(ASSETS_DIR + "spikes.png").convert_alpha()
            except:
                for i in range(3):
                    pygame.draw.polygon(self.image, RED, [
                        (i * SPIKE_WIDTH + SPIKE_WIDTH // 2, 0),
                        (i * SPIKE_WIDTH, SPIKE_HEIGHT),
                        (i * SPIKE_WIDTH + SPIKE_WIDTH, SPIKE_HEIGHT)
                    ])
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

class Key(AnimatedSprite):
    def __init__(self, x, y):
        super().__init__()
        self.original_image = pygame.Surface((KEY_SIZE, KEY_SIZE), pygame.SRCALPHA)
        try:
            self.original_image = pygame.image.load(ASSETS_DIR + "key.png").convert_alpha()
        except:
            pygame.draw.circle(self.original_image, YELLOW, (10, 15), 8)
            pygame.draw.rect(self.original_image, YELLOW, (8, 15, 20, 6), border_radius=2)
            pygame.draw.rect(self.original_image, YELLOW, (20, 10, 6, 15), border_radius=2)
            pygame.draw.rect(self.original_image, YELLOW, (20, 20, 6, 15), border_radius=2)
        
        self.image = self.original_image.copy()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.collected = False
        self.float_offset = 0
        self.float_speed = 0.05
        self.float_range = 5

    def update(self):
        if self.collected:
            self.kill()
            return
        
        self.update_animation()
        
        self.float_offset = (self.float_offset + self.float_speed) % (2 * 3.14159)
        float_y = int(5 * pygame.sin(self.float_offset))
        
        scaled_size = int(KEY_SIZE * (0.95 + 0.05 * pygame.sin(self.float_offset * 2)))
        if scaled_size != KEY_SIZE and scaled_size > 10:
            self.image = pygame.transform.scale(self.original_image, (scaled_size, scaled_size))
        else:
            self.image = self.original_image.copy()
        
        new_rect = self.image.get_rect()
        new_rect.centerx = self.rect.centerx
        new_rect.centery = self.rect.centery + float_y
        self.rect = new_rect
        self.rect.x = self.rect.x
        self.rect.y = self.rect.y + float_y

class Door(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.locked_image = pygame.Surface((DOOR_WIDTH, DOOR_HEIGHT), pygame.SRCALPHA)
        self.unlocked_image = pygame.Surface((DOOR_WIDTH, DOOR_HEIGHT), pygame.SRCALPHA)
        
        try:
            self.locked_image = pygame.image.load(ASSETS_DIR + "door_locked.png").convert_alpha()
            self.unlocked_image = pygame.image.load(ASSETS_DIR + "door_unlocked.png").convert_alpha()
        except:
            pygame.draw.rect(self.locked_image, DARK_GRAY, (0, 0, DOOR_WIDTH, DOOR_HEIGHT), border_radius=3)
            pygame.draw.rect(self.unlocked_image, GREEN, (0, 0, DOOR_WIDTH, DOOR_HEIGHT), border_radius=3)
        
        self.image = self.locked_image
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.unlocked = False
        self.glow_intensity = 0
        self.glow_direction = 1

    def update(self):
        if self.unlocked:
            self.image = self.unlocked_image
            
            self.glow_intensity += 0.05 * self.glow_direction
            if self.glow_intensity >= 1:
                self.glow_direction = -1
            elif self.glow_intensity <= 0:
                self.glow_direction = 1
        else:
            self.image = self.locked_image

class GravitySwitch(AnimatedSprite):
    def __init__(self, x, y, direction="down"):
        super().__init__()
        self.direction = direction
        self.triggered = False
        self.animation_speed = 15
        
        if direction == "down":
            try:
                self.image = pygame.image.load(ASSETS_DIR + "gravity_switch_down.png").convert_alpha()
            except:
                self.image = pygame.Surface((40, 40), pygame.SRCALPHA)
                pygame.draw.rect(self.image, PURPLE, (0, 0, 40, 40), border_radius=5)
                pygame.draw.polygon(self.image, WHITE, [(20, 30), (10, 10), (30, 10)])
        else:
            try:
                self.image = pygame.image.load(ASSETS_DIR + "gravity_switch_up.png").convert_alpha()
            except:
                self.image = pygame.Surface((40, 40), pygame.SRCALPHA)
                pygame.draw.rect(self.image, PURPLE, (0, 0, 40, 40), border_radius=5)
                pygame.draw.polygon(self.image, WHITE, [(20, 10), (10, 30), (30, 30)])
        
        self.original_image = self.image.copy()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.pulse_scale = 1.0
        self.pulse_speed = 0.1

    def update(self):
        if not self.triggered:
            self.update_animation()
            
            scale_factor = 1.0 + 0.05 * pygame.sin(self.animation_timer * 0.2)
            if scale_factor != 1.0:
                new_size = (int(40 * scale_factor), int(40 * scale_factor))
                self.image = pygame.transform.scale(self.original_image, new_size)
                old_center = self.rect.center
                self.rect = self.image.get_rect()
                self.rect.center = old_center
        else:
            self.image.set_alpha(128)

class Coin(AnimatedSprite):
    def __init__(self, x, y, is_gem=False):
        super().__init__()
        self.is_gem = is_gem
        self.collected = False
        self.animation_speed = 8
        
        if is_gem:
            try:
                self.original_image = pygame.image.load(ASSETS_DIR + "gem.png").convert_alpha()
            except:
                self.original_image = pygame.Surface((COIN_SIZE, COIN_SIZE), pygame.SRCALPHA)
                pygame.draw.circle(self.original_image, CYAN, (COIN_SIZE // 2, COIN_SIZE // 2), COIN_SIZE // 2)
        else:
            try:
                self.original_image = pygame.image.load(ASSETS_DIR + "coin.png").convert_alpha()
            except:
                self.original_image = pygame.Surface((COIN_SIZE, COIN_SIZE), pygame.SRCALPHA)
                pygame.draw.circle(self.original_image, GOLD, (COIN_SIZE // 2, COIN_SIZE // 2), COIN_SIZE // 2)
        
        self.image = self.original_image.copy()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.rotation_angle = 0
        self.float_offset = 0
        self.points = 10

    def update(self):
        if self.collected:
            self.kill()
            return
        
        self.update_animation()
        
        self.float_offset = (self.float_offset + 0.08) % (2 * 3.14159)
        float_y = int(3 * pygame.sin(self.float_offset))
        
        scale_width = int(COIN_SIZE * (0.6 + 0.4 * abs(pygame.cos(self.animation_frame * 1.57))))
        
        if scale_width < 5:
            scale_width = 5
        
        self.image = pygame.transform.scale(self.original_image, (scale_width, COIN_SIZE))
        
        center_x = self.rect.centerx
        center_y = self.rect.centery + float_y
        
        self.rect = self.image.get_rect()
        self.rect.centerx = center_x
        self.rect.centery = center_y

class Spring(AnimatedSprite):
    def __init__(self, x, y, inverted=False):
        super().__init__()
        self.inverted = inverted
        self.compressed = False
        self.compression_timer = 0
        self.animation_speed = 5
        
        try:
            if inverted:
                self.original_image = pygame.image.load(ASSETS_DIR + "spring_inverted.png").convert_alpha()
            else:
                self.original_image = pygame.image.load(ASSETS_DIR + "spring.png").convert_alpha()
        except:
            self.original_image = pygame.Surface((SPRING_WIDTH, SPRING_HEIGHT), pygame.SRCALPHA)
            if inverted:
                pygame.draw.rect(self.original_image, ORANGE, (5, 5, 30, 20), border_radius=2)
            else:
                pygame.draw.rect(self.original_image, ORANGE, (5, 5, 30, 20), border_radius=2)
        
        self.image = self.original_image.copy()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.bounce_force = SPRING_JUMP_FORCE

    def compress(self):
        self.compressed = True
        self.compression_timer = 20
        
        if self.inverted:
            self.image = pygame.transform.scale(self.original_image, (SPRING_WIDTH, SPRING_HEIGHT - 10))
            self.rect = self.image.get_rect()
            self.rect.x = self.rect.x
            self.rect.y = self.rect.y + 10
        else:
            self.image = pygame.transform.scale(self.original_image, (SPRING_WIDTH, SPRING_HEIGHT - 10))
            old_bottom = self.rect.bottom
            self.rect = self.image.get_rect()
            self.rect.x = self.rect.x
            self.rect.bottom = old_bottom

    def update(self):
        self.update_animation()
        
        if self.compressed:
            self.compression_timer -= 1
            if self.compression_timer <= 0:
                self.compressed = False
                self.image = self.original_image.copy()
                self.rect = self.image.get_rect()

class Portal(AnimatedSprite):
    def __init__(self, x, y, linked_portal=None, color="purple"):
        super().__init__()
        self.color = color
        self.linked_portal = linked_portal
        self.animation_speed = 6
        self.rotation_angle = 0
        
        try:
            if color == "purple":
                self.original_image = pygame.image.load(ASSETS_DIR + "portal_purple.png").convert_alpha()
            else:
                self.original_image = pygame.image.load(ASSETS_DIR + "portal_blue.png").convert_alpha()
        except:
            self.original_image = pygame.Surface((PORTAL_WIDTH, PORTAL_HEIGHT), pygame.SRCALPHA)
            if color == "purple":
                pygame.draw.ellipse(self.original_image, PURPLE, (0, 0, PORTAL_WIDTH, PORTAL_HEIGHT))
            else:
                pygame.draw.ellipse(self.original_image, CYAN, (0, 0, PORTAL_WIDTH, PORTAL_HEIGHT))
        
        self.image = self.original_image.copy()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.cooldown = 0
        self.cooldown_max = 30

    def set_linked_portal(self, portal):
        self.linked_portal = portal

    def teleport_player(self, player):
        if self.cooldown > 0 or self.linked_portal is None:
            return False
        
        player.rect.centerx = self.linked_portal.rect.centerx
        player.rect.centery = self.linked_portal.rect.centery
        
        self.cooldown = self.cooldown_max
        self.linked_portal.cooldown = self.linked_portal.cooldown_max
        
        return True

    def update(self):
        self.update_animation()
        
        if self.cooldown > 0:
            self.cooldown -= 1
        
        self.rotation_angle = (self.rotation_angle + 5) % 360
        
        alpha = int(255 * (0.8 + 0.2 * pygame.sin(self.animation_frame * 0.5)))
        temp_image = self.original_image.copy()
        temp_image.set_alpha(alpha)
        
        scale_factor = 1.0 + 0.05 * pygame.sin(self.animation_timer * 0.1)
        if scale_factor != 1.0:
            new_width = int(PORTAL_WIDTH * scale_factor)
            new_height = int(PORTAL_HEIGHT * scale_factor)
            temp_image = pygame.transform.scale(temp_image, (new_width, new_height))
        
        self.image = temp_image
        
        old_center = self.rect.center
        self.rect = self.image.get_rect()
        self.rect.center = old_center

class Checkpoint(AnimatedSprite):
    def __init__(self, x, y):
        super().__init__()
        self.activated = False
        self.animation_speed = 10
        
        self.image = pygame.Surface((30, 60), pygame.SRCALPHA)
        pygame.draw.rect(self.image, DARK_GRAY, (10, 0, 10, 60))
        pygame.draw.polygon(self.image, RED, [(20, 5), (20, 30), (50, 17)])
        
        self.original_image = self.image.copy()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.flag_angle = 0

    def activate(self):
        self.activated = True
        self.image = pygame.Surface((30, 60), pygame.SRCALPHA)
        pygame.draw.rect(self.image, DARK_GRAY, (10, 0, 10, 60))
        pygame.draw.polygon(self.image, GREEN, [(20, 5), (20, 30), (50, 17)])
        self.original_image = self.image.copy()

    def update(self):
        self.update_animation()
        
        if self.activated:
            wave_offset = 5 * pygame.sin(self.animation_timer * 0.2)
            self.rect.y = self.rect.y

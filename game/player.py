#!/usr/bin/env python
# -*- coding: utf-8 -*-

import pygame
from .settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((PLAYER_WIDTH, PLAYER_HEIGHT))
        self.image.fill(BLUE)
        try:
            self.image = pygame.image.load(ASSETS_DIR + "player.png").convert_alpha()
        except:
            pass
        self.original_image = self.image.copy()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        self.velocity_x = 0
        self.velocity_y = 0
        
        self.gravity_direction = GRAVITY_NORMAL
        self.on_ground = False
        self.has_key = False
        self.coins = 0
        self.gems = 0
        
        self.facing_right = True
        self.animation_frame = 0
        self.animation_timer = 0
        self.invincible = False
        self.invincible_timer = 0

    def update(self, platforms, spikes, keys, doors, gravity_switches, coins=None, springs=None, portals=None):
        self.velocity_y += GRAVITY * self.gravity_direction
        
        if self.velocity_y > 15:
            self.velocity_y = 15
        elif self.velocity_y < -15:
            self.velocity_y = -15
        
        self.animation_timer += 1
        if self.animation_timer >= 10:
            self.animation_timer = 0
            self.animation_frame = (self.animation_frame + 1) % 4
        
        if self.invincible:
            self.invincible_timer -= 1
            if self.invincible_timer <= 0:
                self.invincible = False
                self.image.set_alpha(255)
        
        self.rect.x += self.velocity_x
        self.check_horizontal_collisions(platforms)
        
        self.rect.y += self.velocity_y
        self.check_vertical_collisions(platforms)
        
        self.check_spike_collision(spikes)
        self.check_key_collision(keys)
        self.check_door_collision(doors)
        self.check_gravity_switch_collision(gravity_switches)
        
        if coins is not None:
            self.check_coin_collision(coins)
        
        if springs is not None:
            self.check_spring_collision(springs)
        
        if portals is not None:
            self.check_portal_collision(portals)
        
        self.check_boundaries()

    def check_horizontal_collisions(self, platforms):
        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.velocity_x > 0:
                    self.rect.right = platform.rect.left
                elif self.velocity_x < 0:
                    self.rect.left = platform.rect.right
                self.velocity_x = 0

    def check_vertical_collisions(self, platforms):
        self.on_ground = False
        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.gravity_direction == GRAVITY_NORMAL:
                    if self.velocity_y > 0:
                        self.rect.bottom = platform.rect.top
                        self.on_ground = True
                        self.velocity_y = 0
                    elif self.velocity_y < 0:
                        self.rect.top = platform.rect.bottom
                        self.velocity_y = 0
                else:
                    if self.velocity_y < 0:
                        self.rect.top = platform.rect.bottom
                        self.on_ground = True
                        self.velocity_y = 0
                    elif self.velocity_y > 0:
                        self.rect.bottom = platform.rect.top
                        self.velocity_y = 0

    def check_spike_collision(self, spikes):
        if self.invincible:
            return None
            
        for spike in spikes:
            if self.rect.colliderect(spike.rect):
                self.kill()
                return "death"
        return None

    def check_key_collision(self, keys):
        for key in keys:
            if not key.collected and self.rect.colliderect(key.rect):
                key.collected = True
                self.has_key = True
                return "key_collected"
        return None

    def check_door_collision(self, doors):
        for door in doors:
            if self.rect.colliderect(door.rect):
                if self.has_key:
                    door.unlocked = True
                    self.has_key = False
                    return "door_unlocked"
                elif door.unlocked:
                    return "level_complete"
        return None

    def check_gravity_switch_collision(self, switches):
        for switch in switches:
            if self.rect.colliderect(switch.rect) and not switch.triggered:
                self.toggle_gravity()
                switch.triggered = True
                pygame.time.set_timer(pygame.USEREVENT + 1, 500)
                return "gravity_switched"
        return None

    def check_coin_collision(self, coins):
        for coin in coins:
            if not coin.collected and self.rect.colliderect(coin.rect):
                coin.collected = True
                if coin.is_gem:
                    self.gems += 1
                else:
                    self.coins += 1
                return "coin_collected"
        return None

    def check_spring_collision(self, springs):
        for spring in springs:
            if self.rect.colliderect(spring.rect):
                if spring.inverted:
                    if self.gravity_direction == GRAVITY_INVERTED and self.velocity_y < 0:
                        self.velocity_y = spring.bounce_force
                        spring.compress()
                        return "spring_bounce"
                else:
                    if self.gravity_direction == GRAVITY_NORMAL and self.velocity_y > 0:
                        self.velocity_y = -spring.bounce_force
                        spring.compress()
                        return "spring_bounce"
        return None

    def check_portal_collision(self, portals):
        for portal in portals:
            if self.rect.colliderect(portal.rect):
                if portal.teleport_player(self):
                    return "teleported"
        return None

    def check_boundaries(self):
        if self.rect.x < 0:
            self.rect.x = 0
        elif self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
        
        if self.rect.top > SCREEN_HEIGHT + 100 or self.rect.bottom < -100:
            self.kill()

    def move_left(self):
        self.velocity_x = -PLAYER_SPEED
        self.facing_right = False

    def move_right(self):
        self.velocity_x = PLAYER_SPEED
        self.facing_right = True

    def stop(self):
        self.velocity_x = 0

    def jump(self):
        if self.on_ground:
            if self.gravity_direction == GRAVITY_NORMAL:
                self.velocity_y = -JUMP_FORCE
            else:
                self.velocity_y = JUMP_FORCE
            self.on_ground = False

    def toggle_gravity(self):
        self.gravity_direction *= -1
        self.velocity_y = 0
        
        if self.gravity_direction == GRAVITY_INVERTED:
            self.image = pygame.transform.flip(self.original_image, False, True)
        else:
            self.image = self.original_image.copy()

    def make_invincible(self, duration=120):
        self.invincible = True
        self.invincible_timer = duration

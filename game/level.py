#!/usr/bin/env python
# -*- coding: utf-8 -*-

import pygame
from .settings import *
from .platform import Platform, MovingPlatform
from .objects import Spike, Key, Door, GravitySwitch, Coin, Spring, Portal

class Level:
    def __init__(self, level_number):
        self.level_number = level_number
        self.platforms = pygame.sprite.Group()
        self.moving_platforms = pygame.sprite.Group()
        self.spikes = pygame.sprite.Group()
        self.keys = pygame.sprite.Group()
        self.doors = pygame.sprite.Group()
        self.gravity_switches = pygame.sprite.Group()
        self.coins = pygame.sprite.Group()
        self.springs = pygame.sprite.Group()
        self.portals = pygame.sprite.Group()
        
        self.player_start_x = 50
        self.player_start_y = SCREEN_HEIGHT - 100
        self.background_color_top = SKY_BLUE
        self.background_color_bottom = (50, 100, 180)
        
        self.load_level()

    def load_level(self):
        if self.level_number == 1:
            self.create_level_1()
        elif self.level_number == 2:
            self.create_level_2()
        elif self.level_number == 3:
            self.create_level_3()
        else:
            self.create_level_1()

    def create_level_1(self):
        self.background_color_top = SKY_BLUE
        self.background_color_bottom = (50, 100, 180)
        self.player_start_x = 50
        self.player_start_y = SCREEN_HEIGHT - 100
        
        bottom_platform = Platform(0, SCREEN_HEIGHT - PLATFORM_HEIGHT, SCREEN_WIDTH)
        self.platforms.add(bottom_platform)
        
        top_platform = Platform(0, 0, SCREEN_WIDTH)
        self.platforms.add(top_platform)
        
        platform1 = Platform(200, SCREEN_HEIGHT - 150, 150)
        self.platforms.add(platform1)
        
        coin1 = Coin(250, SCREEN_HEIGHT - 200)
        coin2 = Coin(300, SCREEN_HEIGHT - 200)
        self.coins.add(coin1, coin2)
        
        platform2 = Platform(450, SCREEN_HEIGHT - 250, 150)
        self.platforms.add(platform2)
        
        key = Key(500, SCREEN_HEIGHT - 300)
        self.keys.add(key)
        
        door = Door(SCREEN_WIDTH - 100, SCREEN_HEIGHT - PLATFORM_HEIGHT - DOOR_HEIGHT)
        self.doors.add(door)
        
        gravity_switch = GravitySwitch(250, SCREEN_HEIGHT - 190, "up")
        self.gravity_switches.add(gravity_switch)
        
        ceiling_platform1 = Platform(100, 100, 200)
        self.platforms.add(ceiling_platform1)
        
        coin3 = Coin(150, 150, is_gem=True)
        self.coins.add(coin3)
        
        spring1 = Spring(100, 100 - SPRING_HEIGHT, inverted=True)
        self.springs.add(spring1)
        
        ceiling_platform2 = Platform(400, 150, 200)
        self.platforms.add(ceiling_platform2)
        
        coin4 = Coin(450, 200)
        coin5 = Coin(500, 200)
        self.coins.add(coin4, coin5)
        
        gravity_switch2 = GravitySwitch(450, 190, "down")
        self.gravity_switches.add(gravity_switch2)
        
        portal1 = Portal(350, SCREEN_HEIGHT - PLATFORM_HEIGHT - PORTAL_HEIGHT, color="purple")
        portal2 = Portal(600, 150, color="blue")
        portal1.set_linked_portal(portal2)
        portal2.set_linked_portal(portal1)
        self.portals.add(portal1, portal2)

    def create_level_2(self):
        self.background_color_top = DARK_GRAY
        self.background_color_bottom = (20, 20, 60)
        self.player_start_x = 50
        self.player_start_y = 50
        
        bottom_platform = Platform(0, SCREEN_HEIGHT - PLATFORM_HEIGHT, SCREEN_WIDTH)
        self.platforms.add(bottom_platform)
        
        top_platform = Platform(0, 0, SCREEN_WIDTH)
        self.platforms.add(top_platform)
        
        platform1 = Platform(100, 100, 150)
        self.platforms.add(platform1)
        
        coin1 = Coin(150, 60)
        coin2 = Coin(200, 60)
        self.coins.add(coin1, coin2)
        
        spike1 = Spike(300, 100 - SPIKE_HEIGHT, inverted=True)
        self.spikes.add(spike1)
        
        gravity_switch1 = GravitySwitch(150, 60, "down")
        self.gravity_switches.add(gravity_switch1)
        
        platform2 = Platform(400, SCREEN_HEIGHT - 150, 150)
        self.platforms.add(platform2)
        
        spring1 = Spring(420, SCREEN_HEIGHT - 150 - SPRING_HEIGHT)
        self.springs.add(spring1)
        
        spike2 = Spike(200, SCREEN_HEIGHT - PLATFORM_HEIGHT - SPIKE_HEIGHT)
        self.spikes.add(spike2)
        
        gravity_switch2 = GravitySwitch(450, SCREEN_HEIGHT - 190, "up")
        self.gravity_switches.add(gravity_switch2)
        
        key = Key(550, 60)
        self.keys.add(key)
        
        gem1 = Coin(600, 60, is_gem=True)
        self.coins.add(gem1)
        
        platform3 = Platform(500, 100, 150)
        self.platforms.add(platform3)
        
        door = Door(SCREEN_WIDTH - 100, SCREEN_HEIGHT - PLATFORM_HEIGHT - DOOR_HEIGHT)
        self.doors.add(door)
        
        moving_platform = MovingPlatform(250, SCREEN_HEIGHT - 200, 100, PLATFORM_HEIGHT, move_x=200, move_y=0)
        self.moving_platforms.add(moving_platform)
        
        portal1 = Portal(50, SCREEN_HEIGHT - PLATFORM_HEIGHT - PORTAL_HEIGHT, color="purple")
        portal2 = Portal(350, 100 - PORTAL_HEIGHT, color="blue")
        portal1.set_linked_portal(portal2)
        portal2.set_linked_portal(portal1)
        self.portals.add(portal1, portal2)
        
        platform4 = Platform(0, 200, 100)
        self.platforms.add(platform4)
        
        coin3 = Coin(30, 150)
        self.coins.add(coin3)

    def create_level_3(self):
        self.background_color_top = DEEP_PURPLE
        self.background_color_bottom = (30, 10, 50)
        self.player_start_x = 50
        self.player_start_y = SCREEN_HEIGHT - 100
        
        bottom_platform = Platform(0, SCREEN_HEIGHT - PLATFORM_HEIGHT, 300)
        self.platforms.add(bottom_platform)
        
        top_platform = Platform(0, 0, SCREEN_WIDTH)
        self.platforms.add(top_platform)
        
        platform1 = Platform(100, 100, 200)
        self.platforms.add(platform1)
        
        coin1 = Coin(150, 60)
        coin2 = Coin(200, 60)
        coin3 = Coin(250, 60)
        self.coins.add(coin1, coin2, coin3)
        
        gravity_switch1 = GravitySwitch(150, SCREEN_HEIGHT - PLATFORM_HEIGHT - 40, "up")
        self.gravity_switches.add(gravity_switch1)
        
        spring1 = Spring(100, SCREEN_HEIGHT - PLATFORM_HEIGHT - SPRING_HEIGHT)
        self.springs.add(spring1)
        
        spike1 = Spike(350, 100 - SPIKE_HEIGHT, inverted=True)
        self.spikes.add(spike1)
        
        key = Key(600, 60)
        self.keys.add(key)
        
        gem1 = Coin(650, 60, is_gem=True)
        self.coins.add(gem1)
        
        platform2 = Platform(500, 100, 200)
        self.platforms.add(platform2)
        
        gravity_switch2 = GravitySwitch(550, 60, "down")
        self.gravity_switches.add(gravity_switch2)
        
        spring2 = Spring(500, 100 - SPRING_HEIGHT, inverted=True)
        self.springs.add(spring2)
        
        bottom_platform2 = Platform(400, SCREEN_HEIGHT - PLATFORM_HEIGHT, SCREEN_WIDTH - 400)
        self.platforms.add(bottom_platform2)
        
        spike2 = Spike(300, SCREEN_HEIGHT - PLATFORM_HEIGHT - SPIKE_HEIGHT)
        self.spikes.add(spike2)
        
        door = Door(SCREEN_WIDTH - 100, SCREEN_HEIGHT - PLATFORM_HEIGHT - DOOR_HEIGHT)
        self.doors.add(door)
        
        moving_platform1 = MovingPlatform(300, SCREEN_HEIGHT - 200, 100, PLATFORM_HEIGHT, move_x=0, move_y=200)
        self.moving_platforms.add(moving_platform1)
        
        coin4 = Coin(330, SCREEN_HEIGHT - 250)
        self.coins.add(coin4)
        
        moving_platform2 = MovingPlatform(100, 300, 100, PLATFORM_HEIGHT, move_x=300, move_y=0)
        self.moving_platforms.add(moving_platform2)
        
        platform3 = Platform(0, 200, 150)
        self.platforms.add(platform3)
        
        coin5 = Coin(50, 150, is_gem=True)
        self.coins.add(coin5)
        
        portal1 = Portal(0, 200 - PORTAL_HEIGHT, color="purple")
        portal2 = Portal(650, 300 - PORTAL_HEIGHT, color="blue")
        portal1.set_linked_portal(portal2)
        portal2.set_linked_portal(portal1)
        self.portals.add(portal1, portal2)
        
        platform4 = Platform(650, 300, 150)
        self.platforms.add(platform4)
        
        gravity_switch3 = GravitySwitch(700, 260, "up")
        self.gravity_switches.add(gravity_switch3)
        
        coin6 = Coin(700, 250)
        self.coins.add(coin6)
        
        spring3 = Spring(650, 300 - SPRING_HEIGHT, inverted=True)
        self.springs.add(spring3)

    def update(self):
        self.moving_platforms.update()
        self.keys.update()
        self.doors.update()
        self.gravity_switches.update()
        self.coins.update()
        self.springs.update()
        self.portals.update()
        
        all_platforms = list(self.platforms) + list(self.moving_platforms)
        return all_platforms

    def draw(self, screen):
        for y in range(SCREEN_HEIGHT):
            t = y / SCREEN_HEIGHT
            r = int(self.background_color_top[0] * (1 - t) + self.background_color_bottom[0] * t)
            g = int(self.background_color_top[1] * (1 - t) + self.background_color_bottom[1] * t)
            b = int(self.background_color_top[2] * (1 - t) + self.background_color_bottom[2] * t)
            pygame.draw.line(screen, (r, g, b), (0, y), (SCREEN_WIDTH, y))
        
        self.platforms.draw(screen)
        self.moving_platforms.draw(screen)
        self.spikes.draw(screen)
        self.keys.draw(screen)
        self.doors.draw(screen)
        self.gravity_switches.draw(screen)
        self.coins.draw(screen)
        self.springs.draw(screen)
        self.portals.draw(screen)

    def get_player_start_position(self):
        return self.player_start_x, self.player_start_y

    def reset_gravity_switches(self):
        for switch in self.gravity_switches:
            switch.triggered = False

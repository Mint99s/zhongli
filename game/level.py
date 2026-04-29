#!/usr/bin/env python
# -*- coding: utf-8 -*-

import pygame
from .settings import *
from .platform import Platform, MovingPlatform
from .objects import Spike, Key, Door, GravitySwitch

class Level:
    def __init__(self, level_number):
        self.level_number = level_number
        self.platforms = pygame.sprite.Group()
        self.moving_platforms = pygame.sprite.Group()
        self.spikes = pygame.sprite.Group()
        self.keys = pygame.sprite.Group()
        self.doors = pygame.sprite.Group()
        self.gravity_switches = pygame.sprite.Group()
        self.player_start_x = 50
        self.player_start_y = SCREEN_HEIGHT - 100
        self.background_color = LIGHT_BLUE
        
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
        self.background_color = LIGHT_BLUE
        self.player_start_x = 50
        self.player_start_y = SCREEN_HEIGHT - 100
        
        bottom_platform = Platform(0, SCREEN_HEIGHT - PLATFORM_HEIGHT, SCREEN_WIDTH)
        self.platforms.add(bottom_platform)
        
        top_platform = Platform(0, 0, SCREEN_WIDTH)
        self.platforms.add(top_platform)
        
        platform1 = Platform(200, SCREEN_HEIGHT - 150, 150)
        self.platforms.add(platform1)
        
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
        
        ceiling_platform2 = Platform(400, 150, 200)
        self.platforms.add(ceiling_platform2)
        
        gravity_switch2 = GravitySwitch(450, 190, "down")
        self.gravity_switches.add(gravity_switch2)

    def create_level_2(self):
        self.background_color = DARK_GRAY
        self.player_start_x = 50
        self.player_start_y = 50
        
        bottom_platform = Platform(0, SCREEN_HEIGHT - PLATFORM_HEIGHT, SCREEN_WIDTH)
        self.platforms.add(bottom_platform)
        
        top_platform = Platform(0, 0, SCREEN_WIDTH)
        self.platforms.add(top_platform)
        
        platform1 = Platform(100, 100, 150)
        self.platforms.add(platform1)
        
        spike1 = Spike(300, 100 - SPIKE_HEIGHT, inverted=True)
        self.spikes.add(spike1)
        
        gravity_switch1 = GravitySwitch(150, 60, "down")
        self.gravity_switches.add(gravity_switch1)
        
        platform2 = Platform(400, SCREEN_HEIGHT - 150, 150)
        self.platforms.add(platform2)
        
        spike2 = Spike(200, SCREEN_HEIGHT - PLATFORM_HEIGHT - SPIKE_HEIGHT)
        self.spikes.add(spike2)
        
        gravity_switch2 = GravitySwitch(450, SCREEN_HEIGHT - 190, "up")
        self.gravity_switches.add(gravity_switch2)
        
        key = Key(550, 60)
        self.keys.add(key)
        
        platform3 = Platform(500, 100, 150)
        self.platforms.add(platform3)
        
        door = Door(SCREEN_WIDTH - 100, SCREEN_HEIGHT - PLATFORM_HEIGHT - DOOR_HEIGHT)
        self.doors.add(door)
        
        moving_platform = MovingPlatform(250, SCREEN_HEIGHT - 200, 100, PLATFORM_HEIGHT, move_x=200, move_y=0)
        self.moving_platforms.add(moving_platform)

    def create_level_3(self):
        self.background_color = PURPLE
        self.player_start_x = 50
        self.player_start_y = SCREEN_HEIGHT - 100
        
        bottom_platform = Platform(0, SCREEN_HEIGHT - PLATFORM_HEIGHT, 300)
        self.platforms.add(bottom_platform)
        
        top_platform = Platform(0, 0, SCREEN_WIDTH)
        self.platforms.add(top_platform)
        
        platform1 = Platform(100, 100, 200)
        self.platforms.add(platform1)
        
        gravity_switch1 = GravitySwitch(150, SCREEN_HEIGHT - PLATFORM_HEIGHT - 40, "up")
        self.gravity_switches.add(gravity_switch1)
        
        spike1 = Spike(350, 100 - SPIKE_HEIGHT, inverted=True)
        self.spikes.add(spike1)
        
        key = Key(600, 60)
        self.keys.add(key)
        
        platform2 = Platform(500, 100, 200)
        self.platforms.add(platform2)
        
        gravity_switch2 = GravitySwitch(550, 60, "down")
        self.gravity_switches.add(gravity_switch2)
        
        bottom_platform2 = Platform(400, SCREEN_HEIGHT - PLATFORM_HEIGHT, SCREEN_WIDTH - 400)
        self.platforms.add(bottom_platform2)
        
        spike2 = Spike(300, SCREEN_HEIGHT - PLATFORM_HEIGHT - SPIKE_HEIGHT)
        self.spikes.add(spike2)
        
        door = Door(SCREEN_WIDTH - 100, SCREEN_HEIGHT - PLATFORM_HEIGHT - DOOR_HEIGHT)
        self.doors.add(door)
        
        moving_platform1 = MovingPlatform(300, SCREEN_HEIGHT - 200, 100, PLATFORM_HEIGHT, move_x=0, move_y=200)
        self.moving_platforms.add(moving_platform1)
        
        moving_platform2 = MovingPlatform(100, 300, 100, PLATFORM_HEIGHT, move_x=300, move_y=0)
        self.moving_platforms.add(moving_platform2)
        
        platform3 = Platform(0, 200, 150)
        self.platforms.add(platform3)
        
        platform4 = Platform(650, 300, 150)
        self.platforms.add(platform4)
        
        gravity_switch3 = GravitySwitch(700, 260, "up")
        self.gravity_switches.add(gravity_switch3)

    def update(self):
        self.moving_platforms.update()
        self.keys.update()
        self.doors.update()
        
        all_platforms = list(self.platforms) + list(self.moving_platforms)
        return all_platforms

    def draw(self, screen):
        screen.fill(self.background_color)
        
        self.platforms.draw(screen)
        self.moving_platforms.draw(screen)
        self.spikes.draw(screen)
        self.keys.draw(screen)
        self.doors.draw(screen)
        self.gravity_switches.draw(screen)

    def get_player_start_position(self):
        return self.player_start_x, self.player_start_y

    def reset_gravity_switches(self):
        for switch in self.gravity_switches:
            switch.triggered = False

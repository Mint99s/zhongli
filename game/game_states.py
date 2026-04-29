#!/usr/bin/env python
# -*- coding: utf-8 -*-

import pygame
import random
import math
from .settings import *
from .player import Player
from .level import Level
from .utils import get_chinese_font, render_text, ParticleSystem

class GameState:
    def __init__(self, screen):
        self.screen = screen
        self.particle_system = ParticleSystem()
        self.animation_timer = 0

    def draw_gradient_background(self, color_top, color_bottom):
        for y in range(SCREEN_HEIGHT):
            t = y / SCREEN_HEIGHT
            r = int(color_top[0] * (1 - t) + color_bottom[0] * t)
            g = int(color_top[1] * (1 - t) + color_bottom[1] * t)
            b = int(color_top[2] * (1 - t) + color_bottom[2] * t)
            pygame.draw.line(self.screen, (r, g, b), (0, y), (SCREEN_WIDTH, y))

class MenuState(GameState):
    def __init__(self, screen):
        super().__init__(screen)
        self.selected_option = 0
        self.options = ["开始游戏", "退出游戏"]
        self.title_offset = 0
        self.title_direction = 1

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.selected_option = (self.selected_option - 1) % len(self.options)
            elif event.key == pygame.K_DOWN:
                self.selected_option = (self.selected_option + 1) % len(self.options)
            elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                if self.selected_option == 0:
                    return "playing"
                else:
                    return "quit"
        return "menu"

    def update(self):
        self.animation_timer += 1
        
        self.title_offset += 0.3 * self.title_direction
        if self.title_offset > 10 or self.title_offset < -10:
            self.title_direction *= -1
        
        if self.animation_timer % 30 == 0:
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(100, SCREEN_HEIGHT - 100)
            colors = [PURPLE, CYAN, PINK, GOLD, SKY_BLUE]
            self.particle_system.emit(x, y, colors[random.randint(0, len(colors) - 1)], count=5)
        
        self.particle_system.update()

    def draw(self):
        self.draw_gradient_background(SKY_BLUE, (50, 100, 180))
        
        self.particle_system.draw(self.screen)
        
        title_y = 120 + self.title_offset
        render_text(self.screen, "重力反转跳跃", FONT_SIZE_LARGE, 
                    (SCREEN_WIDTH // 2, title_y), PURPLE, center=True)
        
        render_text(self.screen, "平台跳跃游戏", FONT_SIZE_MEDIUM, 
                    (SCREEN_WIDTH // 2, 220), DARK_BLUE, center=True)
        
        for i, option in enumerate(self.options):
            color = BLACK if i != self.selected_option else RED
            y = 350 + i * 70
            
            if i == self.selected_option:
                button_rect = pygame.Rect(SCREEN_WIDTH // 2 - 120, y - 15, 240, 50)
                pygame.draw.rect(self.screen, LIGHT_PURPLE, button_rect, border_radius=10)
                pygame.draw.rect(self.screen, PURPLE, button_rect, width=3, border_radius=10)
                
                render_text(self.screen, ">", FONT_SIZE_MEDIUM, 
                            (SCREEN_WIDTH // 2 - 150, y), RED, center=True)
            
            render_text(self.screen, option, FONT_SIZE_MEDIUM, 
                        (SCREEN_WIDTH // 2, y), color, center=True)
        
        render_text(self.screen, "操作说明", FONT_SIZE_SMALL, 
                    (SCREEN_WIDTH // 2, 480), BLACK, center=True)
        
        render_text(self.screen, "←→ 移动 | 空格 跳跃 | 触碰紫色开关反转重力", 
                    FONT_SIZE_TINY, (SCREEN_WIDTH // 2, 520), DARK_GRAY, center=True)
        
        render_text(self.screen, "收集金币 | 寻找钥匙 | 躲避尖刺 | 利用弹簧和传送门", 
                    FONT_SIZE_TINY, (SCREEN_WIDTH // 2, 550), DARK_GRAY, center=True)

class PlayingState(GameState):
    def __init__(self, screen):
        super().__init__(screen)
        self.current_level = 1
        self.max_level = 3
        self.level = None
        self.player = None
        self.all_sprites = pygame.sprite.Group()
        self.level_coins = 0
        self.level_gems = 0
        self.reset_level()

    def reset_level(self):
        self.level = Level(self.current_level)
        player_x, player_y = self.level.get_player_start_position()
        self.player = Player(player_x, player_y)
        self.all_sprites = pygame.sprite.Group()
        self.all_sprites.add(self.player)
        self.level_coins = 0
        self.level_gems = 0

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                return "menu"
            elif event.key == pygame.K_SPACE or event.key == pygame.K_UP:
                self.player.jump()
            elif event.key == pygame.K_r:
                self.reset_level()
        elif event.type == pygame.USEREVENT + 1:
            self.level.reset_gravity_switches()
            pygame.time.set_timer(pygame.USEREVENT + 1, 0)
        return "playing"

    def update(self):
        self.animation_timer += 1
        
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.player.move_left()
        elif keys[pygame.K_RIGHT]:
            self.player.move_right()
        else:
            self.player.stop()
        
        all_platforms = self.level.update()
        
        game_result = self.player.update(
            all_platforms,
            self.level.spikes,
            self.level.keys,
            self.level.doors,
            self.level.gravity_switches,
            self.level.coins,
            self.level.springs,
            self.level.portals
        )
        
        if game_result == "coin_collected":
            self.level_coins += 1
            self.particle_system.emit(
                self.player.rect.centerx, 
                self.player.rect.centery, 
                GOLD, 
                count=15
            )
        elif game_result == "key_collected":
            self.particle_system.emit(
                self.player.rect.centerx, 
                self.player.rect.centery, 
                YELLOW, 
                count=20
            )
        elif game_result == "gravity_switched":
            colors = [PURPLE, LIGHT_PURPLE, MAGENTA]
            for color in colors:
                self.particle_system.emit(
                    self.player.rect.centerx, 
                    self.player.rect.centery, 
                    color, 
                    count=10
                )
        elif game_result == "spring_bounce":
            self.particle_system.emit(
                self.player.rect.centerx, 
                self.player.rect.bottom, 
                ORANGE, 
                count=10
            )
        elif game_result == "teleported":
            self.particle_system.emit(
                self.player.rect.centerx, 
                self.player.rect.centery, 
                PURPLE, 
                count=20
            )
        
        if not self.player.alive():
            return "death"
        
        if game_result == "level_complete":
            return self.next_level()
        
        self.particle_system.update()
        
        return "playing"

    def next_level(self):
        if self.current_level < self.max_level:
            self.current_level += 1
            self.reset_level()
            return "playing"
        else:
            return "victory"

    def draw(self):
        self.level.draw(self.screen)
        
        self.particle_system.draw(self.screen)
        
        self.all_sprites.draw(self.screen)
        
        hud_rect = pygame.Rect(10, 10, 180, 120)
        pygame.draw.rect(self.screen, (0, 0, 0), hud_rect, border_radius=10)
        pygame.draw.rect(self.screen, (30, 30, 60), hud_rect, width=2, border_radius=10)
        
        render_text(self.screen, f"关卡: {self.current_level}/{self.max_level}", 
                    FONT_SIZE_TINY, (20, 20), WHITE)
        
        gravity_text = "重力: ↓" if self.player.gravity_direction == GRAVITY_NORMAL else "重力: ↑"
        gravity_color = PURPLE if self.player.gravity_direction == GRAVITY_INVERTED else CYAN
        render_text(self.screen, gravity_text, FONT_SIZE_TINY, (20, 45), gravity_color)
        
        render_text(self.screen, f"金币: {self.player.coins}", 
                    FONT_SIZE_TINY, (20, 70), GOLD)
        
        render_text(self.screen, f"宝石: {self.player.gems}", 
                    FONT_SIZE_TINY, (20, 95), CYAN)
        
        if self.player.has_key:
            key_hint_rect = pygame.Rect(SCREEN_WIDTH - 60, 10, 50, 40)
            pygame.draw.rect(self.screen, (0, 0, 0), key_hint_rect, border_radius=8)
            pygame.draw.rect(self.screen, GOLD, key_hint_rect, width=2, border_radius=8)
            render_text(self.screen, "🔑", FONT_SIZE_SMALL, (SCREEN_WIDTH - 35, 30), YELLOW, center=True)
        
        hint_text = "按 R 重新开始 | ESC 返回菜单"
        hint_rect = pygame.Rect(SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT - 40, 300, 35)
        pygame.draw.rect(self.screen, (0, 0, 0), hint_rect, border_radius=8)
        pygame.draw.rect(self.screen, (80, 80, 120), hint_rect, width=2, border_radius=8)
        render_text(self.screen, hint_text, FONT_SIZE_TINY, 
                    (SCREEN_WIDTH // 2, SCREEN_HEIGHT - 28), LIGHT_GRAY, center=True)

class DeathState(GameState):
    def __init__(self, screen):
        super().__init__(screen)
        self.selected_option = 0
        self.options = ["重新开始", "返回菜单"]
        self.shake_offset = 0
        self.shake_timer = 0

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.selected_option = (self.selected_option - 1) % len(self.options)
            elif event.key == pygame.K_DOWN:
                self.selected_option = (self.selected_option + 1) % len(self.options)
            elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                if self.selected_option == 0:
                    return "restart"
                else:
                    return "menu"
        return "death"

    def update(self):
        self.animation_timer += 1
        self.shake_timer += 1
        
        if self.shake_timer < 30:
            self.shake_offset = random.randint(-5, 5)
        else:
            self.shake_offset = 0
        
        if self.animation_timer % 20 == 0:
            x = random.randint(100, SCREEN_WIDTH - 100)
            y = random.randint(100, SCREEN_HEIGHT - 100)
            self.particle_system.emit(x, y, RED, count=8)
        
        self.particle_system.update()

    def draw(self):
        self.draw_gradient_background((40, 0, 0), (20, 0, 0))
        
        offset_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        offset_surface.set_colorkey((0, 0, 0))
        
        self.particle_system.draw(offset_surface)
        
        title_x = SCREEN_WIDTH // 2 + self.shake_offset
        title_y = 180 + self.shake_offset
        
        render_text(offset_surface, "游戏结束", FONT_SIZE_LARGE, 
                    (title_x, title_y), RED, center=True)
        
        render_text(offset_surface, "你被尖刺击中了！", FONT_SIZE_SMALL, 
                    (SCREEN_WIDTH // 2, 260), ORANGE, center=True)
        
        for i, option in enumerate(self.options):
            color = WHITE if i != self.selected_option else YELLOW
            y = 350 + i * 70
            
            if i == self.selected_option:
                button_rect = pygame.Rect(SCREEN_WIDTH // 2 - 120, y - 15, 240, 50)
                pygame.draw.rect(offset_surface, (100, 50, 50), button_rect, border_radius=10)
                pygame.draw.rect(offset_surface, RED, button_rect, width=3, border_radius=10)
                
                render_text(offset_surface, ">", FONT_SIZE_MEDIUM, 
                            (SCREEN_WIDTH // 2 - 150, y), YELLOW, center=True)
            
            render_text(offset_surface, option, FONT_SIZE_MEDIUM, 
                        (SCREEN_WIDTH // 2, y), color, center=True)
        
        self.screen.blit(offset_surface, (self.shake_offset // 2, self.shake_offset // 2))

class VictoryState(GameState):
    def __init__(self, screen):
        super().__init__(screen)
        self.selected_option = 0
        self.options = ["再玩一次", "返回菜单"]
        self.confetti_timer = 0

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.selected_option = (self.selected_option - 1) % len(self.options)
            elif event.key == pygame.K_DOWN:
                self.selected_option = (self.selected_option + 1) % len(self.options)
            elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                if self.selected_option == 0:
                    return "restart"
                else:
                    return "menu"
        return "victory"

    def update(self):
        self.animation_timer += 1
        self.confetti_timer += 1
        
        if self.confetti_timer % 15 == 0:
            x = random.randint(0, SCREEN_WIDTH)
            y = 0
            colors = [RED, GREEN, BLUE, YELLOW, PURPLE, PINK, GOLD, CYAN, ORANGE]
            for _ in range(3):
                self.particle_system.emit(
                    x + random.randint(-50, 50), 
                    y, 
                    colors[random.randint(0, len(colors) - 1)], 
                    count=3
                )
        
        self.particle_system.update()

    def draw(self):
        self.draw_gradient_background((50, 150, 50), (20, 80, 20))
        
        self.particle_system.draw(self.screen)
        
        render_text(self.screen, "恭喜通关!", FONT_SIZE_LARGE, 
                    (SCREEN_WIDTH // 2, 160), YELLOW, center=True)
        
        render_text(self.screen, "你已完成所有关卡!", FONT_SIZE_MEDIUM, 
                    (SCREEN_WIDTH // 2, 240), WHITE, center=True)
        
        star_positions = [
            (200, 300),
            (400, 280),
            (600, 300)
        ]
        
        for pos in star_positions:
            star_size = 30 + 10 * math.sin(self.animation_timer * 0.1 + pos[0])
            pygame.draw.polygon(self.screen, GOLD, [
                (pos[0], pos[1] - star_size),
                (pos[0] + star_size // 3, pos[1] - star_size // 3),
                (pos[0] + star_size, pos[1]),
                (pos[0] + star_size // 3, pos[1] + star_size // 3),
                (pos[0], pos[1] + star_size),
                (pos[0] - star_size // 3, pos[1] + star_size // 3),
                (pos[0] - star_size, pos[1]),
                (pos[0] - star_size // 3, pos[1] - star_size // 3),
            ])
            pygame.draw.polygon(self.screen, (255, 230, 100), [
                (pos[0], pos[1] - star_size // 2),
                (pos[0] + star_size // 5, pos[1] - star_size // 5),
                (pos[0] + star_size // 2, pos[1]),
                (pos[0] + star_size // 5, pos[1] + star_size // 5),
                (pos[0], pos[1] + star_size // 2),
                (pos[0] - star_size // 5, pos[1] + star_size // 5),
                (pos[0] - star_size // 2, pos[1]),
                (pos[0] - star_size // 5, pos[1] - star_size // 5),
            ])
        
        for i, option in enumerate(self.options):
            color = WHITE if i != self.selected_option else YELLOW
            y = 400 + i * 70
            
            if i == self.selected_option:
                button_rect = pygame.Rect(SCREEN_WIDTH // 2 - 120, y - 15, 240, 50)
                pygame.draw.rect(self.screen, (50, 150, 50), button_rect, border_radius=10)
                pygame.draw.rect(self.screen, GOLD, button_rect, width=3, border_radius=10)
                
                render_text(self.screen, ">", FONT_SIZE_MEDIUM, 
                            (SCREEN_WIDTH // 2 - 150, y), YELLOW, center=True)
            
            render_text(self.screen, option, FONT_SIZE_MEDIUM, 
                        (SCREEN_WIDTH // 2, y), color, center=True)

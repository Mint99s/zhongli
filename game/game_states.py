#!/usr/bin/env python
# -*- coding: utf-8 -*-

import pygame
from .settings import *
from .player import Player
from .level import Level

class GameState:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.Font(None, 74)
        self.small_font = pygame.font.Font(None, 48)

class MenuState(GameState):
    def __init__(self, screen):
        super().__init__(screen)
        self.selected_option = 0
        self.options = ["开始游戏", "退出游戏"]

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
        pass

    def draw(self):
        self.screen.fill(LIGHT_BLUE)
        
        title = self.font.render("重力反转跳跃", True, PURPLE)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 150))
        self.screen.blit(title, title_rect)
        
        subtitle = self.small_font.render("平台跳跃游戏", True, BLUE)
        subtitle_rect = subtitle.get_rect(center=(SCREEN_WIDTH // 2, 220))
        self.screen.blit(subtitle, subtitle_rect)
        
        for i, option in enumerate(self.options):
            color = BLACK if i != self.selected_option else RED
            text = self.small_font.render(option, True, color)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, 350 + i * 60))
            self.screen.blit(text, text_rect)
            
            if i == self.selected_option:
                arrow = self.small_font.render(">", True, RED)
                arrow_rect = arrow.get_rect(center=(SCREEN_WIDTH // 2 - 100, 350 + i * 60))
                self.screen.blit(arrow, arrow_rect)
        
        controls_title = self.small_font.render("操作说明", True, BLACK)
        controls_rect = controls_title.get_rect(center=(SCREEN_WIDTH // 2, 480))
        self.screen.blit(controls_title, controls_rect)
        
        controls_text = self.small_font.render("←→ 移动 | 空格 跳跃", True, DARK_GRAY)
        controls_text_rect = controls_text.get_rect(center=(SCREEN_WIDTH // 2, 520))
        self.screen.blit(controls_text, controls_text_rect)

class PlayingState(GameState):
    def __init__(self, screen):
        super().__init__(screen)
        self.current_level = 1
        self.max_level = 3
        self.level = None
        self.player = None
        self.all_sprites = pygame.sprite.Group()
        self.reset_level()

    def reset_level(self):
        self.level = Level(self.current_level)
        player_x, player_y = self.level.get_player_start_position()
        self.player = Player(player_x, player_y)
        self.all_sprites = pygame.sprite.Group()
        self.all_sprites.add(self.player)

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
            self.level.gravity_switches
        )
        
        if not self.player.alive():
            return "death"
        
        if game_result == "level_complete":
            return self.next_level()
        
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
        self.all_sprites.draw(self.screen)
        
        level_text = self.small_font.render(f"关卡: {self.current_level}/{self.max_level}", True, BLACK)
        self.screen.blit(level_text, (10, 10))
        
        gravity_text = "重力: ↓" if self.player.gravity_direction == GRAVITY_NORMAL else "重力: ↑"
        gravity_surface = self.small_font.render(gravity_text, True, PURPLE)
        self.screen.blit(gravity_surface, (10, 50))
        
        if self.player.has_key:
            key_text = self.small_font.render("🔑", True, YELLOW)
            self.screen.blit(key_text, (10, 90))
        
        hint_text = self.small_font.render("按 R 重新开始 | ESC 返回菜单", True, DARK_GRAY)
        hint_rect = hint_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 30))
        self.screen.blit(hint_text, hint_rect)

class DeathState(GameState):
    def __init__(self, screen):
        super().__init__(screen)
        self.selected_option = 0
        self.options = ["重新开始", "返回菜单"]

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
        pass

    def draw(self):
        self.screen.fill(BLACK)
        
        title = self.font.render("游戏结束", True, RED)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 200))
        self.screen.blit(title, title_rect)
        
        for i, option in enumerate(self.options):
            color = WHITE if i != self.selected_option else YELLOW
            text = self.small_font.render(option, True, color)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, 350 + i * 60))
            self.screen.blit(text, text_rect)
            
            if i == self.selected_option:
                arrow = self.small_font.render(">", True, YELLOW)
                arrow_rect = arrow.get_rect(center=(SCREEN_WIDTH // 2 - 100, 350 + i * 60))
                self.screen.blit(arrow, arrow_rect)

class VictoryState(GameState):
    def __init__(self, screen):
        super().__init__(screen)
        self.selected_option = 0
        self.options = ["再玩一次", "返回菜单"]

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
        pass

    def draw(self):
        self.screen.fill(GREEN)
        
        title = self.font.render("恭喜通关!", True, YELLOW)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 200))
        self.screen.blit(title, title_rect)
        
        subtitle = self.small_font.render("你已完成所有关卡!", True, WHITE)
        subtitle_rect = subtitle.get_rect(center=(SCREEN_WIDTH // 2, 270))
        self.screen.blit(subtitle, subtitle_rect)
        
        for i, option in enumerate(self.options):
            color = WHITE if i != self.selected_option else YELLOW
            text = self.small_font.render(option, True, color)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, 380 + i * 60))
            self.screen.blit(text, text_rect)
            
            if i == self.selected_option:
                arrow = self.small_font.render(">", True, YELLOW)
                arrow_rect = arrow.get_rect(center=(SCREEN_WIDTH // 2 - 100, 380 + i * 60))
                self.screen.blit(arrow, arrow_rect)

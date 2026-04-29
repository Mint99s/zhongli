#!/usr/bin/env python
# -*- coding: utf-8 -*-

import pygame
import sys
import random
from .settings import *

def get_chinese_font(size):
    font_names = [
        "simhei",
        "simsun",
        "msyh",
        "microsoftyahei",
        "mingliu",
        "pingfang",
        "hiraginosansgb",
        "arialunicodems",
        "notosanscjksc",
        "notosanscjktc"
    ]
    
    for font_name in font_names:
        try:
            font = pygame.font.Font(font_name, size)
            test_surface = font.render("测试", True, BLACK)
            if test_surface:
                return font
        except:
            continue
    
    try:
        if sys.platform == "win32":
            font_paths = [
                "C:/Windows/Fonts/simhei.ttf",
                "C:/Windows/Fonts/simsun.ttc",
                "C:/Windows/Fonts/msyh.ttc",
                "C:/Windows/Fonts/msyhl.ttc",
                "C:/Windows/Fonts/simkai.ttf"
            ]
            for font_path in font_paths:
                try:
                    font = pygame.font.Font(font_path, size)
                    return font
                except:
                    continue
    except:
        pass
    
    return pygame.font.Font(None, size)

def render_text(screen, text, size, position, color, center=False):
    font = get_chinese_font(size)
    text_surface = font.render(text, True, color)
    
    if center:
        text_rect = text_surface.get_rect(center=position)
        screen.blit(text_surface, text_rect)
    else:
        screen.blit(text_surface, position)
    
    return text_surface

def draw_gradient(screen, color_top, color_bottom, rect=None):
    if rect is None:
        rect = screen.get_rect()
    
    width = rect.width
    height = rect.height
    
    delta_r = (color_bottom[0] - color_top[0]) / height
    delta_g = (color_bottom[1] - color_top[1]) / height
    delta_b = (color_bottom[2] - color_top[2]) / height
    
    for y in range(height):
        r = int(color_top[0] + delta_r * y)
        g = int(color_top[1] + delta_g * y)
        b = int(color_top[2] + delta_b * y)
        pygame.draw.line(screen, (r, g, b), 
                        (rect.x, rect.y + y), 
                        (rect.x + width, rect.y + y))

def draw_rounded_rect(screen, color, rect, radius=10, border_width=0):
    if border_width == 0:
        pygame.draw.rect(screen, color, rect, border_radius=radius)
    else:
        pygame.draw.rect(screen, color, rect, width=border_width, border_radius=radius)

class Particle:
    def __init__(self, x, y, color, velocity_x=None, velocity_y=None, life=None):
        self.x = x
        self.y = y
        self.color = color
        self.size = 3 + random.randint(0, 3)
        
        if velocity_x is None:
            self.velocity_x = (random.randint(0, 100) / 100 - 0.5) * PARTICLE_SPEED
        else:
            self.velocity_x = velocity_x
        
        if velocity_y is None:
            self.velocity_y = (random.randint(0, 100) / 100 - 0.5) * PARTICLE_SPEED
        else:
            self.velocity_y = velocity_y
        
        self.life = life if life is not None else PARTICLE_MAX_AGE
        self.max_life = self.life

    def update(self):
        self.x += self.velocity_x
        self.y += self.velocity_y
        self.life -= 1
        return self.life > 0

    def draw(self, screen):
        alpha = int(255 * (self.life / self.max_life))
        temp_surface = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
        pygame.draw.circle(temp_surface, (*self.color, alpha), 
                          (self.size, self.size), self.size)
        screen.blit(temp_surface, (int(self.x - self.size), int(self.y - self.size)))

class ParticleSystem:
    def __init__(self):
        self.particles = []

    def emit(self, x, y, color, count=10):
        for _ in range(count):
            particle = Particle(x, y, color)
            self.particles.append(particle)

    def emit_directional(self, x, y, color, direction, count=10):
        for _ in range(count):
            if direction == "up":
                vy = -PARTICLE_SPEED * (0.5 + random.randint(0, 100) / 100)
                vx = (random.randint(0, 100) / 100 - 0.5) * PARTICLE_SPEED
            elif direction == "down":
                vy = PARTICLE_SPEED * (0.5 + random.randint(0, 100) / 100)
                vx = (random.randint(0, 100) / 100 - 0.5) * PARTICLE_SPEED
            elif direction == "left":
                vx = -PARTICLE_SPEED * (0.5 + random.randint(0, 100) / 100)
                vy = (random.randint(0, 100) / 100 - 0.5) * PARTICLE_SPEED
            else:
                vx = PARTICLE_SPEED * (0.5 + random.randint(0, 100) / 100)
                vy = (random.randint(0, 100) / 100 - 0.5) * PARTICLE_SPEED
            
            particle = Particle(x, y, color, vx, vy)
            self.particles.append(particle)

    def update(self):
        self.particles = [p for p in self.particles if p.update()]

    def draw(self, screen):
        for particle in self.particles:
            particle.draw(screen)

def create_smooth_colors(num_colors, start_color, end_color):
    colors = []
    delta_r = (end_color[0] - start_color[0]) / (num_colors - 1)
    delta_g = (end_color[1] - start_color[1]) / (num_colors - 1)
    delta_b = (end_color[2] - start_color[2]) / (num_colors - 1)
    
    for i in range(num_colors):
        r = int(start_color[0] + delta_r * i)
        g = int(start_color[1] + delta_g * i)
        b = int(start_color[2] + delta_b * i)
        colors.append((r, g, b))
    
    return colors

def lerp_color(color1, color2, t):
    r = int(color1[0] + (color2[0] - color1[0]) * t)
    g = int(color1[1] + (color2[1] - color1[1]) * t)
    b = int(color1[2] + (color2[2] - color1[2]) * t)
    return (r, g, b)

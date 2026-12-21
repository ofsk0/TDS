import pygame
import math
from data import config
from entities.projectile import Projectile

class Tower:
    def __init__(self, x, y):
        self.x = float(x)
        self.y = float(y)
        self.range = config.TOWER_RANGE
        self.damage = config.TOWER_DAMAGE
        self.fire_rate = config.TOWER_FIRE_RATE
        self.cooldown = 0.0
        self.size = config.TOWER_SIZE
        self.color = config.TOWER_COLOR

    def update(self, dt, enemies, projectiles_list):
        """Ищет цель и стреляет"""
        self.cooldown -= dt
        
        if self.cooldown <= 0:
            nearest_enemy = None
            min_dist = self.range

            # Поиск ближайшего живого врага в радиусе
            for enemy in enemies:
                if not enemy.is_alive:
                    continue
                
                dx = (enemy.x + enemy.size / 2) - (self.x + self.size / 2)
                dy = (enemy.y + enemy.size / 2) - (self.y + self.size / 2)
                dist = math.hypot(dx, dy)

                if dist < min_dist:
                    min_dist = dist
                    nearest_enemy = enemy

            # Если цель найдена — стреляем!
            if nearest_enemy:
                # Снаряд вылетает из центра башни
                start_x = self.x + self.size / 2
                start_y = self.y + self.size / 2
                new_proj = Projectile(start_x, start_y, nearest_enemy, self.damage)
                projectiles_list.append(new_proj)
                
                # Сброс таймера перезарядки
                self.cooldown = 1.0 / self.fire_rate

    def draw(self, screen):
        rect = pygame.Rect(self.x, self.y, self.size, self.size)
        pygame.draw.rect(screen, self.color, rect)
        # (Опционально) Рисуем радиус обзора для наглядности
        # pygame.draw.circle(screen, (50, 50, 50), (int(self.x + self.size/2), int(self.y + self.size/2)), int(self.range), 1)
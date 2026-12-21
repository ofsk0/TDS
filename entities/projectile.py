import pygame
import math
from data import config

class Projectile:
    def __init__(self, x, y, target, damage):
        self.x = float(x)
        self.y = float(y)
        self.target = target
        self.damage = damage
        self.speed = config.PROJECTILE_SPEED
        self.size = config.PROJECTILE_SIZE
        self.color = config.PROJECTILE_COLOR
        self.is_active = True

    def update(self, dt):
        """Летит к цели. Если цель умерла или снаряд долетел — деактивируется."""
        if not self.target.is_alive:
            self.is_active = False
            return

        # Вектор до центра цели
        dx = (self.target.x + self.target.size / 2) - (self.x + self.size / 2)
        dy = (self.target.y + self.target.size / 2) - (self.y + self.size / 2)
        distance = math.hypot(dx, dy)

        # Проверка столкновения (расстояние меньше, чем снаряд пролетит за этот кадр + радиус цели)
        if distance < self.speed * dt + self.target.size / 2:
            self.target.take_damage(self.damage)
            self.is_active = False
        else:
            # Движение в сторону цели
            self.x += (dx / distance) * self.speed * dt
            self.y += (dy / distance) * self.speed * dt

    def draw(self, screen):
        rect = pygame.Rect(self.x, self.y, self.size, self.size)
        pygame.draw.rect(screen, self.color, rect)
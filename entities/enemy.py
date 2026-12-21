import pygame
from data import config

class Enemy:
    def __init__(self, x, y):
        self.x = float(x)
        self.y = float(y)
        self.hp = config.ENEMY_HP
        self.size = config.ENEMY_SIZE
        self.color = config.ENEMY_COLOR
        self.speed = config.ENEMY_SPEED
        self.is_alive = True  # Флаг жизни

    def update(self, dt):
        """Двигает врага вправо. Если здоровье <= 0, помечает как мертвого."""
        self.x += self.speed * dt
        if self.hp <= 0:
            self.is_alive = False

    def take_damage(self, amount):
        """Получение урона"""
        self.hp -= amount

    def draw(self, screen):
        """Рисует врага и маленькую полоску здоровья над ним"""
        rect = pygame.Rect(self.x, self.y, self.size, self.size)
        pygame.draw.rect(screen, self.color, rect)
        
        # Полоска здоровья (зеленая, уменьшается при уроне)
        hp_ratio = max(0, self.hp / config.ENEMY_HP)
        hp_width = int(self.size * hp_ratio)
        hp_rect = pygame.Rect(self.x, self.y - 8, hp_width, 4)
        pygame.draw.rect(screen, (0, 255, 0), hp_rect)
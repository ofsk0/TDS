from entities.enemy import Enemy
from entities.tower import Tower

class GameManager:
    def __init__(self):
        # Создаем 1 врага слева и 1 башню по центру пути
        self.enemies = [Enemy(x=50, y=400)]
        self.towers = [Tower(x=400, y=385)] # Чуть выше, чтобы быть по центру врага (400 + 20/2 - 30/2)
        self.projectiles = []

    def update(self, dt):
        # 1. Башни обновляются первыми (они могут создать новые снаряды)
        for tower in self.towers:
            tower.update(dt, self.enemies, self.projectiles)

        # 2. Обновляем снаряды
        for proj in self.projectiles:
            proj.update(dt)

        # 3. Обновляем врагов
        for enemy in self.enemies:
            enemy.update(dt)

        # 4. Очистка: удаляем мертвых врагов и долетевшие снаряды
        self.enemies = [e for e in self.enemies if e.is_alive]
        self.projectiles = [p for p in self.projectiles if p.is_active]

    def draw(self, screen):
        # Порядок отрисовки важен: сначала земля/башни, потом враги, потом снаряды
        for tower in self.towers:
            tower.draw(screen)
        for enemy in self.enemies:
            enemy.draw(screen)
        for proj in self.projectiles:
            proj.draw(screen)
class HealthComponent:
    def __init__(self, max_health):
        self.is_dead = False
        self.max_health = max_health
        self.current_health = max_health

    def damage(self, amount):
        if self.current_health - amount <= 0:
            self.is_dead = True

        self.current_health -= amount

    def heal(self, amount):
        if self.current_health + amount >= self.max_health:
            self.current_health = self.max_health

        self.current_health += amount
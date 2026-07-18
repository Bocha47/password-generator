import random
import string


class Generator:
    """Класс для генерации паролей и ников"""

    def __init__(self):
        self.adjectives = ['Крутой', 'Быстрый', 'Тихий', 'Громкий', 'Смелый',
                           'Умный', 'Дикий', 'Милый', 'Злой', 'Добрый',
                           'Весёлый', 'Грустный', 'Храбрый', 'Ловкий', 'Сильный']
        self.nouns = ['Тигр', 'Орёл', 'Волк', 'Лис', 'Дракон', 'Феникс',
                      'Медведь', 'Сокол', 'Кот', 'Пёс', 'Лев', 'Пантера',
                      'Ястреб', 'Дельфин', 'Конь']

    def generate_nickname(self) -> str:
        """Генерирует случайный ник"""
        adj = random.choice(self.adjectives)
        noun = random.choice(self.nouns)
        num = f"{random.randint(10, 99):02d}"
        return f"{adj}{noun}{num}"

    def generate_password(self, length: int = 12, use_special: bool = True) -> str:
        """Генерирует случайный пароль"""
        chars = string.ascii_letters + string.digits
        if use_special:
            chars += '!@#$%^&*()_+-=[]{}|;:,.<>?'
        return ''.join(random.choice(chars) for _ in range(length))

    def generate_both(self, length: int = 12, use_special: bool = True) -> tuple:
        """Генерирует и ник, и пароль"""
        return self.generate_nickname(), self.generate_password(length, use_special)
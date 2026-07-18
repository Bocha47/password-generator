"""
Консольная версия генератора пароля и ника
Запуск: python -m app.console
"""

import sys
import os
from .generator import Generator


def clear_screen():
    """Очищает экран терминала"""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_header():
    """Печатает заголовок"""
    print("=" * 60)
    print("🔐  ГЕНЕРАТОР ПАРОЛЯ И НИКА  🔐")
    print("=" * 60)
    print("  Версия: 1.0.0")
    print("=" * 60)


def print_menu():
    """Печатает меню"""
    print("\n📋 Выберите действие:")
    print("  1. 🎲 Сгенерировать ник и пароль")
    print("  2. 👤 Сгенерировать только ник")
    print("  3. 🔑 Сгенерировать только пароль")
    print("  4. ⚙️  Настроить длину пароля")
    print("  0. 🚪 Выйти")
    print("-" * 60)


def main():
    """Главная функция"""
    generator = Generator()
    last_password = ""
    password_length = 12

    while True:
        clear_screen()
        print_header()
        print_menu()

        choice = input("\n👉 Ваш выбор (0-4): ").strip()

        if choice == '0':
            print("\n👋 До свидания!")
            sys.exit(0)

        elif choice == '1':
            nickname, password = generator.generate_both(password_length)
            last_password = password
            print(f"\n✅ Сгенерировано!")
            print(f"👤 Ник:    {nickname}")
            print(f"🔑 Пароль: {password}")
            input("\nНажмите Enter для продолжения...")

        elif choice == '2':
            nickname = generator.generate_nickname()
            print(f"\n✅ Сгенерировано!")
            print(f"👤 Ник: {nickname}")
            input("\nНажмите Enter для продолжения...")

        elif choice == '3':
            password = generator.generate_password(password_length)
            last_password = password
            print(f"\n✅ Сгенерировано!")
            print(f"🔑 Пароль: {password}")
            input("\nНажмите Enter для продолжения...")

        elif choice == '4':
            print(f"\n⚙️  Текущая длина пароля: {password_length}")
            try:
                new_length = input("Введите новую длину (6-32): ")
                if new_length.strip():
                    new_length = int(new_length)
                    if 6 <= new_length <= 32:
                        password_length = new_length
                        print(f"✅ Длина изменена на {password_length}")
                    else:
                        print("❌ Длина должна быть от 6 до 32 символов!")
                else:
                    print("ℹ️  Длина не изменена")
            except ValueError:
                print("❌ Введите корректное число!")
            input("\nНажмите Enter для продолжения...")

        else:
            print("\n❌ Неверный выбор!")
            input("\nНажмите Enter для продолжения...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 До свидания!")
        sys.exit(0)
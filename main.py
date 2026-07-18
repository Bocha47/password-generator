import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import pyperclip
from generator import Generator


class PasswordGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🔐 Генератор пароля и ника")
        self.root.geometry("600x500")
        self.root.resizable(False, False)

        # Создаём генератор
        self.generator = Generator()

        # Настройка стилей
        self.setup_styles()

        # Создаём интерфейс
        self.create_widgets()

        # Генерируем при запуске
        self.generate_all()

    def setup_styles(self):
        """Настройка цветовой схемы"""
        self.colors = {
            'bg': '#f0f4f8',
            'white': '#ffffff',
            'primary': '#4A90D9',
            'success': '#27AE60',
            'dark': '#2C3E50',
            'gray': '#95A5A6'
        }
        self.root.configure(bg=self.colors['bg'])

    def create_widgets(self):
        """Создание всех виджетов"""

        # Заголовок
        title_frame = tk.Frame(self.root, bg=self.colors['bg'])
        title_frame.pack(pady=15)

        title = tk.Label(title_frame, text="🔐 Генератор пароля и ника",
                         font=('Segoe UI', 20, 'bold'),
                         bg=self.colors['bg'], fg=self.colors['dark'])
        title.pack()

        subtitle = tk.Label(title_frame, text="Создавайте надёжные пароли и уникальные ники",
                            font=('Segoe UI', 10),
                            bg=self.colors['bg'], fg=self.colors['gray'])
        subtitle.pack()

        # Рамка с результатами
        result_frame = tk.LabelFrame(self.root, text="Результат",
                                     font=('Segoe UI', 12, 'bold'),
                                     bg='white', fg=self.colors['dark'],
                                     padx=15, pady=15)
        result_frame.pack(pady=10, padx=20, fill='both')

        # Ник
        nick_frame = tk.Frame(result_frame, bg='white')
        nick_frame.pack(pady=8, fill='x')

        tk.Label(nick_frame, text="👤 Ник:", font=('Segoe UI', 12, 'bold'),
                 bg='white', fg=self.colors['dark']).pack(side='left')

        self.nick_var = tk.StringVar()
        self.nick_label = tk.Label(nick_frame, textvariable=self.nick_var,
                                   font=('Consolas', 14),
                                   bg='white', fg=self.colors['primary'])
        self.nick_label.pack(side='left', padx=15, expand=True)

        # Кнопка копирования ника
        btn_copy_nick = tk.Button(nick_frame, text="📋 Копировать",
                                  font=('Segoe UI', 9),
                                  bg=self.colors['primary'], fg='white',
                                  command=self.copy_nick,
                                  padx=10, pady=5, cursor='hand2')
        btn_copy_nick.pack(side='right')

        # Разделитель
        ttk.Separator(result_frame, orient='horizontal').pack(fill='x', pady=5)

        # Пароль
        pass_frame = tk.Frame(result_frame, bg='white')
        pass_frame.pack(pady=8, fill='x')

        tk.Label(pass_frame, text="🔑 Пароль:", font=('Segoe UI', 12, 'bold'),
                 bg='white', fg=self.colors['dark']).pack(side='left')

        self.pass_var = tk.StringVar()
        self.pass_label = tk.Label(pass_frame, textvariable=self.pass_var,
                                   font=('Consolas', 14),
                                   bg='white', fg=self.colors['success'])
        self.pass_label.pack(side='left', padx=15, expand=True)

        # Кнопка копирования пароля
        btn_copy_pass = tk.Button(pass_frame, text="📋 Копировать",
                                  font=('Segoe UI', 9),
                                  bg=self.colors['success'], fg='white',
                                  command=self.copy_password,
                                  padx=10, pady=5, cursor='hand2')
        btn_copy_pass.pack(side='right')

        # Настройки
        settings_frame = tk.LabelFrame(self.root, text="Настройки",
                                       font=('Segoe UI', 10, 'bold'),
                                       bg=self.colors['bg'], fg=self.colors['dark'])
        settings_frame.pack(pady=10, padx=20, fill='x')

        # Длина пароля
        length_frame = tk.Frame(settings_frame, bg=self.colors['bg'])
        length_frame.pack(pady=5, padx=10, fill='x')

        tk.Label(length_frame, text="Длина пароля:",
                 font=('Segoe UI', 10), bg=self.colors['bg']).pack(side='left', padx=5)

        self.length_var = tk.IntVar(value=12)
        length_spinbox = tk.Spinbox(length_frame, from_=6, to=32,
                                    textvariable=self.length_var,
                                    width=8, font=('Segoe UI', 10))
        length_spinbox.pack(side='left', padx=5)

        # Чекбоксы
        checkbox_frame = tk.Frame(settings_frame, bg=self.colors['bg'])
        checkbox_frame.pack(pady=5, padx=10, fill='x')

        self.use_special = tk.BooleanVar(value=True)
        tk.Checkbutton(checkbox_frame, text="Использовать спецсимволы",
                       variable=self.use_special, bg=self.colors['bg'],
                       font=('Segoe UI', 10)).pack(side='left', padx=10)

        self.auto_copy = tk.BooleanVar(value=True)
        tk.Checkbutton(checkbox_frame, text="Автокопирование пароля",
                       variable=self.auto_copy, bg=self.colors['bg'],
                       font=('Segoe UI', 10)).pack(side='left', padx=10)

        # Кнопка генерации
        btn_generate = tk.Button(self.root, text="🎲 Сгенерировать",
                                 font=('Segoe UI', 14, 'bold'),
                                 bg=self.colors['primary'], fg='white',
                                 command=self.generate_all,
                                 padx=30, pady=12, cursor='hand2',
                                 relief='raised', bd=0)
        btn_generate.pack(pady=15)

        # Статус бар
        self.status = tk.Label(self.root, text="💡 Нажмите кнопку для генерации",
                               font=('Segoe UI', 9),
                               bg=self.colors['bg'], fg=self.colors['gray'])
        self.status.pack(pady=5)

        # История (опционально)
        history_frame = tk.LabelFrame(self.root, text="История",
                                      font=('Segoe UI', 10, 'bold'),
                                      bg=self.colors['bg'], fg=self.colors['dark'])
        history_frame.pack(pady=5, padx=20, fill='both', expand=True)

        self.history_text = scrolledtext.ScrolledText(history_frame,
                                                      height=4,
                                                      font=('Consolas', 9),
                                                      bg='white',
                                                      state='disabled')
        self.history_text.pack(fill='both', expand=True, padx=5, pady=5)

    def generate_all(self):
        """Генерирует ник и пароль"""
        try:
            length = self.length_var.get()
            use_special = self.use_special.get()

            nickname, password = self.generator.generate_both(length, use_special)

            self.nick_var.set(nickname)
            self.pass_var.set(password)

            self.status.config(text="✅ Сгенерировано успешно!", fg=self.colors['success'])

            # Автокопирование
            if self.auto_copy.get():
                self.copy_password(show_message=False)
                self.status.config(text="✅ Сгенерировано! Пароль скопирован", fg=self.colors['success'])

            # Добавляем в историю
            self.add_to_history(nickname, password)

        except Exception as e:
            messagebox.showerror("Ошибка", f"Произошла ошибка: {str(e)}")

    def copy_nick(self):
        """Копирует ник в буфер обмена"""
        nick = self.nick_var.get()
        if nick:
            try:
                pyperclip.copy(nick)
                self.status.config(text="✅ Ник скопирован!", fg='#2196F3')
            except:
                messagebox.showerror("Ошибка", "Не удалось скопировать ник")

    def copy_password(self, show_message=True):
        """Копирует пароль в буфер обмена"""
        password = self.pass_var.get()
        if password:
            try:
                pyperclip.copy(password)
                if show_message:
                    self.status.config(text="✅ Пароль скопирован!", fg='#2196F3')
            except:
                messagebox.showerror("Ошибка", "Не удалось скопировать пароль")

    def add_to_history(self, nickname, password):
        """Добавляет запись в историю"""
        self.history_text.config(state='normal')
        from datetime import datetime
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.history_text.insert('1.0', f"[{timestamp}] Ник: {nickname} | Пароль: {password}\n")
        self.history_text.config(state='disabled')
        # Ограничиваем историю 50 строками
        lines = self.history_text.get('1.0', 'end').count('\n')
        if lines > 50:
            self.history_text.config(state='normal')
            self.history_text.delete('end-2l', 'end-1l')
            self.history_text.config(state='disabled')


if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGeneratorApp(root)
    root.mainloop()
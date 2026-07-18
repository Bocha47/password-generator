import tkinter as tk
from tkinter import ttk, messagebox
import pyperclip
from .generator import Generator


class PasswordGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🔐 Генератор пароля и ника")
        self.root.geometry("500x400")
        self.root.resizable(False, False)

        self.generator = Generator()
        self.create_widgets()
        self.generate()

    def create_widgets(self):
        # Заголовок
        tk.Label(self.root, text="🔐 Генератор",
                 font=('Arial', 20, 'bold')).pack(pady=20)

        # Результаты
        frame = tk.Frame(self.root)
        frame.pack(pady=10, padx=20, fill='both')

        # Ник
        tk.Label(frame, text="👤 Ник:", font=('Arial', 12, 'bold')).pack(anchor='w')
        self.nick_label = tk.Label(frame, text="", font=('Courier', 14),
                                   bg='white', relief='ridge', pady=5)
        self.nick_label.pack(fill='x', pady=5)

        # Пароль
        tk.Label(frame, text="🔑 Пароль:", font=('Arial', 12, 'bold')).pack(anchor='w', pady=(10, 0))
        self.pass_label = tk.Label(frame, text="", font=('Courier', 14),
                                   bg='white', relief='ridge', pady=5)
        self.pass_label.pack(fill='x', pady=5)

        # Кнопки
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=20)

        tk.Button(btn_frame, text="🎲 Сгенерировать",
                  font=('Arial', 12), bg='#4CAF50', fg='white',
                  command=self.generate, padx=20, pady=10).pack(side='left', padx=5)

        tk.Button(btn_frame, text="📋 Копировать пароль",
                  font=('Arial', 12), bg='#2196F3', fg='white',
                  command=self.copy_password, padx=20, pady=10).pack(side='left', padx=5)

        self.status = tk.Label(self.root, text="", font=('Arial', 10), fg='green')
        self.status.pack(pady=10)

    def generate(self):
        nickname = self.generator.generate_nickname()
        password = self.generator.generate_password()
        self.nick_label.config(text=nickname)
        self.pass_label.config(text=password)
        self.status.config(text="✅ Сгенерировано!")

    def copy_password(self):
        password = self.pass_label.cget('text')
        if password:
            try:
                pyperclip.copy(password)
                self.status.config(text="✅ Пароль скопирован!")
            except:
                messagebox.showerror("Ошибка", "Не удалось скопировать")


if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGeneratorApp(root)
    root.mainloop()
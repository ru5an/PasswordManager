import customtkinter as ctk
import json
import os
from database.db_manager import db
from security.crypto_utils import crypto_manager

SETTINGS_FILE = "settings.json"

class LoginWindow(ctk.CTk):
    def __init__(self, on_login_success):
        super().__init__()
        self.on_login_success = on_login_success
        self.title("MyVault - Авторизація")
        self.geometry("400x450")
        
        ctk.CTkLabel(self, text="Вхід / Реєстрація", font=("Arial", 24)).pack(pady=30)

        self.entry_user = ctk.CTkEntry(self, placeholder_text="Ім'я користувача")
        self.entry_user.pack(pady=10)

        self.entry_pass = ctk.CTkEntry(self, placeholder_text="Пароль", show="*")
        self.entry_pass.pack(pady=10)

        ctk.CTkButton(self, text="Увійти", command=self.login).pack(pady=10)
        ctk.CTkButton(self, text="Зареєструватися", command=self.register, fg_color="green").pack(pady=10)

        self.status = ctk.CTkLabel(self, text="", text_color="red")
        self.status.pack(pady=10)

        self.load_last_user()

    def load_last_user(self):
        if os.path.exists(SETTINGS_FILE):
            try:
                with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    last_user = data.get("last_user", "")
                    if last_user:
                        self.entry_user.insert(0, last_user)
                        self.entry_pass.focus() 
            except Exception:
                pass

    def save_last_user(self, username):
        data = {"last_user": username}
        try:
            with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
                json.dump(data, f)
        except Exception as e:
            print(f"Не вдалося зберегти налаштування: {e}")

    def login(self):
        username = self.entry_user.get()
        password = self.entry_pass.get()
        
        user_data = db.get_user(username)
        
        if user_data:
            user_id, stored_hash, salt = user_data
            
            if crypto_manager.hash_password(password, salt) == stored_hash:
                
                self.save_last_user(username)
                
                key = crypto_manager.get_key_from_password(password, salt)
                self.on_login_success(user_id, key)
            else:
                self.status.configure(text="Невірний пароль!")
        else:
            self.status.configure(text="Користувача не знайдено!")

    def register(self):
        username = self.entry_user.get()
        password = self.entry_pass.get()
        
        if not username or not password:
            self.status.configure(text="Заповніть всі поля!")
            return

        salt = crypto_manager.generate_salt()
        p_hash = crypto_manager.hash_password(password, salt)
        
        if db.create_user(username, p_hash, salt):
            self.save_last_user(username)
            self.status.configure(text="Успішно! Тепер увійдіть.", text_color="green")
        else:
            self.status.configure(text="Користувач вже існує!", text_color="red")
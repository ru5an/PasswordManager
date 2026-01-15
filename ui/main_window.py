import customtkinter as ctk
import pyperclip
from database.db_manager import db
from security.crypto_utils import crypto_manager

class PasswordDialog(ctk.CTkToplevel):
    def __init__(self, parent, save_callback, data=None):
        super().__init__(parent)
        self.save_callback = save_callback
        self.title("Запис пароля")
        self.geometry("400x500")
        
        self.edit_id = data[0] if data else None

        ctk.CTkLabel(self, text="Сервіс").pack(pady=5)
        self.entry_service = ctk.CTkEntry(self)
        self.entry_service.pack(pady=5)
        if data: self.entry_service.insert(0, data[1])

        ctk.CTkLabel(self, text="Логін").pack(pady=5)
        self.entry_login = ctk.CTkEntry(self)
        self.entry_login.pack(pady=5)
        if data: self.entry_login.insert(0, data[2])

        ctk.CTkLabel(self, text="Пароль").pack(pady=5)
        self.entry_pass = ctk.CTkEntry(self)
        self.entry_pass.pack(pady=5)
        if data: self.entry_pass.insert(0, data[3])

        gen_frame = ctk.CTkFrame(self)
        gen_frame.pack(pady=10, padx=20, fill="x")
        
        ctk.CTkLabel(gen_frame, text="Генератор").pack()
        
        self.slider = ctk.CTkSlider(gen_frame, from_=8, to=32, number_of_steps=24)
        self.slider.set(12)
        self.slider.pack(pady=5)
        
        self.lbl_len = ctk.CTkLabel(gen_frame, text="Довжина: 12")
        self.lbl_len.pack()
        self.slider.configure(command=lambda v: self.lbl_len.configure(text=f"Довжина: {int(v)}"))

        self.chk_digits = ctk.CTkCheckBox(gen_frame, text="123", onvalue=True, offvalue=False)
        self.chk_digits.pack(side="left", padx=10)
        self.chk_digits.select()
        
        self.chk_symbols = ctk.CTkCheckBox(gen_frame, text="#$%", onvalue=True, offvalue=False)
        self.chk_symbols.pack(side="right", padx=10)
        self.chk_symbols.select()

        ctk.CTkButton(gen_frame, text="Згенерувати", command=self.generate).pack(pady=10)

        ctk.CTkButton(self, text="Зберегти", command=self.save, fg_color="green").pack(pady=20)

    def generate(self):
        pwd = crypto_manager.generate_random_password(
            length=int(self.slider.get()),
            use_digits=self.chk_digits.get(),
            use_symbols=self.chk_symbols.get()
        )
        self.entry_pass.delete(0, 'end')
        self.entry_pass.insert(0, pwd)

    def save(self):
        self.save_callback(
            self.edit_id,
            self.entry_service.get(), 
            self.entry_login.get(), 
            self.entry_pass.get()
        )
        self.destroy()

    
class MainWindow(ctk.CTk):
    def __init__(self, user_id, key):
        super().__init__()
        self.user_id = user_id
        self.key = key
        
        self.title("MyVault - Головна")
        self.geometry("800x600")

        top_bar = ctk.CTkFrame(self, height=50)
        top_bar.pack(fill="x", padx=10, pady=10)
        
        ctk.CTkButton(top_bar, text="+ Новий запис", command=lambda: self.open_dialog()).pack(side="left")
        ctk.CTkButton(top_bar, text="Вихід", command=self.quit, fg_color="red").pack(side="right")

        self.scroll_frame = ctk.CTkScrollableFrame(self)
        self.scroll_frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.refresh_list()

    def refresh_list(self):
        for w in self.scroll_frame.winfo_children(): w.destroy()
        
        rows = db.get_user_passwords(self.user_id)
        
        for row in rows:
            r_id, srv, log, enc_pw = row
            try:
                dec_pw = crypto_manager.decrypt(enc_pw, self.key)
            except:
                dec_pw = "Error"
            
            self.create_row_card(r_id, srv, log, dec_pw)

    def create_row_card(self, r_id, service, login, password):
        card = ctk.CTkFrame(self.scroll_frame)
        card.pack(fill="x", pady=5)

        info = ctk.CTkLabel(card, text=f"Serv: {service}\nLog: {login}", font=("Consolas", 14), anchor="w")
        info.pack(side="left", padx=10, pady=5)

        entry_pw = ctk.CTkEntry(card, width=150, show="*")
        entry_pw.insert(0, password)
        entry_pw.configure(state="readonly")
        entry_pw.pack(side="left", padx=10)

        btn_frame = ctk.CTkFrame(card, fg_color="transparent")
        btn_frame.pack(side="right", padx=10)

        def toggle_show():
            if entry_pw.cget("show") == "*":
                entry_pw.configure(show="")
            else:
                entry_pw.configure(show="*")
        
        ctk.CTkButton(btn_frame, text="👁", width=30, command=toggle_show).pack(side="left", padx=2)

        ctk.CTkButton(btn_frame, text="Copy", width=50, command=lambda: pyperclip.copy(password)).pack(side="left", padx=2)

        ctk.CTkButton(btn_frame, text="Edit", width=50, fg_color="#E6A500", 
                      command=lambda: self.open_dialog((r_id, service, login, password))).pack(side="left", padx=2)

        ctk.CTkButton(btn_frame, text="X", width=30, fg_color="darkred", 
                      command=lambda: self.delete_record(r_id)).pack(side="left", padx=2)

    def delete_record(self, r_id):
        db.delete_password(r_id)
        self.refresh_list()

    def open_dialog(self, data=None):
        PasswordDialog(self, self.save_data, data)

    def save_data(self, r_id, service, login, password):
        enc_pw = crypto_manager.encrypt(password, self.key)
        
        if r_id:
            db.update_password(r_id, service, login, enc_pw)
        else:
            db.add_password(self.user_id, service, login, enc_pw)
        
        self.refresh_list()

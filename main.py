import customtkinter as ctk
from ui.login_window import LoginWindow
from ui.main_window import MainWindow

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

def start_app():
    def on_login_success(user_id, key):
        login_window.destroy()
        app = MainWindow(user_id, key)
        app.mainloop()

    login_window = LoginWindow(on_login_success)
    login_window.mainloop()

if __name__ == "__main__":
    start_app()
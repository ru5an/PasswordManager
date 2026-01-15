# MyVault - Secure Password Manager

**MyVault** is a desktop application built with Python for secure storage and management of personal credentials. It features a modern user interface, robust encryption, and a built-in password generator.

---

## 🚀 Features

* **Secure Authentication:** User registration and login system using hashed passwords and unique salts.
* **Strong Encryption:** All passwords are encrypted using the **Fernet (AES-128)** symmetric algorithm before being saved to the database.
* **Key Derivation:** Master keys are derived from the user's password using **PBKDF2HMAC** with **480,000 iterations** for high security.
* **Password Generator:** Integrated tool to create strong, customizable passwords with adjustable length and character types.
* **Modern UI:** A clean, dark-themed interface powered by `CustomTkinter`.
* **Database Management:** Local storage using SQLite with tables for users and encrypted credentials.
* **Clipboard Integration:** One-click copying of passwords to the clipboard using `pyperclip`.
* **Persistence:** Remembers the last logged-in user through a local `settings.json` file.

---

## 🛡️ Security Architecture

1.  **Password Hashing:** The master password is never stored in plain text. It is hashed using **SHA-256** combined with a unique **16-byte salt**.
2.  **Encryption Key:** Every login session generates a unique encryption key derived from the master password and salt. This key is stored only in memory.
3.  **Data Isolation:** Each record in the database is linked to a specific user ID, ensuring data separation.

---

## 🛠️ Tech Stack

* **Language:** Python 3.x
* **GUI:** [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter)
* **Encryption:** [Cryptography](https://cryptography.io/) library
* **Database:** SQLite3
* **Clipboard:** Pyperclip

---

## 📂 Project Structure

* `main.py`: Entry point of the application.
* `ui/login_window.py`: Handles user authentication and registration.
* `ui/main_window.py`: The dashboard for viewing, adding, and editing passwords.
* `database/db_manager.py`: Manages SQLite connections and SQL queries.
* `security/crypto_utils.py`: Contains logic for encryption, hashing, and password generation.

---

## 📋 Installation & Usage

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/yourusername/myvault.git](https://github.com/yourusername/myvault.git)
    cd myvault
    ```

2.  **Install dependencies:**
    ```bash
    pip install customtkinter cryptography pyperclip
    ```

3.  **Run the app:**
    ```bash
    python main.py
    ```

---

## ⚠️ Disclaimer

This project is for educational purposes. While it uses industry-standard encryption, always ensure you keep your master password safe, as there is no recovery mechanism for encrypted data if the master password is lost.
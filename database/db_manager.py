import sqlite3

class DatabaseManager:
    def __init__(self, db_name: str = "vault.db"):
        self.db_name = db_name
        self._create_tables()

    def _connect(self):
        return sqlite3.connect(self.db_name)

    def _create_tables(self):
        conn = self._connect()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                salt BLOB NOT NULL
            )
        ''')

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS passwords (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                service TEXT NOT NULL,
                login TEXT NOT NULL,
                encrypted_password BLOB NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(user_id) REFERENCES users(id)
            )
        ''')
        conn.commit()
        conn.close()

    def create_user(self, username, password_hash, salt):
        conn = self._connect()
        try:
            conn.execute('INSERT INTO users (username, password_hash, salt) VALUES (?, ?, ?)', 
                         (username, password_hash, salt))
            conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False
        finally:
            conn.close()

    def get_user(self, username):
        conn = self._connect()
        cursor = conn.execute('SELECT id, password_hash, salt FROM users WHERE username = ?', (username,))
        user = cursor.fetchone()
        conn.close()
        return user

    def add_password(self, user_id, service, login, encrypted_password):
        conn = self._connect()
        conn.execute('INSERT INTO passwords (user_id, service, login, encrypted_password) VALUES (?, ?, ?, ?)',
                     (user_id, service, login, encrypted_password))
        conn.commit()
        conn.close()

    def update_password(self, row_id, service, login, encrypted_password):
        conn = self._connect()
        conn.execute('''
            UPDATE passwords 
            SET service=?, login=?, encrypted_password=? 
            WHERE id=?
        ''', (service, login, encrypted_password, row_id))
        conn.commit()
        conn.close()

    def get_user_passwords(self, user_id):
        conn = self._connect()
        cursor = conn.execute('SELECT id, service, login, encrypted_password FROM passwords WHERE user_id = ?', (user_id,))
        rows = cursor.fetchall()
        conn.close()
        return rows

    def delete_password(self, password_id):
        conn = self._connect()
        conn.execute('DELETE FROM passwords WHERE id = ?', (password_id,))
        conn.commit()
        conn.close()

db = DatabaseManager()
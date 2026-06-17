import sqlite3

with sqlite3.connect("users.db") as conn:
    cursor = conn.cursor()

def create_db():
    try:
        cursor.execute(
            '''
            CREATE TABLE IF NOT EXISTS users( 
                   id INTEGER PRIMARY KEY AUTOINCREMENT, 
                   name TEXT NOT NULL,
                   login TEXT NOT NULL,
                   age INTEGER,
                   balance REAL DEFAULT 0.0)
        ''')
        print("База данных успешно была создана")
        
    except Exception as ex:
        print("База данных не может быть создана")

def create_user(name, login, age):

    cursor.execute('INSERT INTO users (name, login, age) VALUES (?, ?, ?)',
                   (name, login, age))
    conn.commit()

def add_balance(balance, login):
    cursor.execute('UPDATE users SET balance = ? WHERE login = ?',
                   (balance, login))
    conn.commit()

if __name__ == "__main__":
    qwestion = str(input("Регистрация/вход в аккаунт: "))
    create_db()
    if qwestion == "регистрация".lower():
        name = str(input("Введи свое имя: "))
        login = str(input("Введи свой логин: "))
        age = int(input("Введи свой возраст: "))
        create_user(name, login, age)
        while True:
            balance = float(input("Введи свой баланс: "))
            add_balance(balance, login)
    elif qwestion == "логин".lower():
        pass
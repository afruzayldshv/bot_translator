import sqlite3
def create_user_table():
    connection=sqlite3.connect('translator_bot.db')
    cursor=connection.cursor()
    sql='''
    CREATE TABLE IF NOT EXISTS  users(
    id  INTEGER PRIMARY KEY AUTOINCREMENT,
    chat_id  INTEGER,
    username TEXT
    );
    '''
    cursor.execute(sql)
    connection.commit()
    connection.close()
    print('users table created')
create_user_table()

def create_translations_table():
    connection=sqlite3.connect('translator_bot.db')
    cursor = connection.cursor()
    sql = '''
        CREATE TABLE IF NOT EXISTS  translations(
        id  INTEGER PRIMARY KEY AUTOINCREMENT,
        language_from TEXT,
        language_to TEXT,
        original text TEXT,
        translated text TEXT,
        user_id INTEGER,
        FOREIGN KEY(user_id) REFERENCES users(id));
        '''
    cursor.execute(sql)
    connection.commit()
    connection.close()
    print('translations table created')
create_translations_table()


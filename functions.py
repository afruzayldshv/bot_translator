import sqlite3
def add_user(chat_id,username):
    connection=sqlite3.connect('translator_bot.db')
    cursor=connection.cursor()
    sql='''
    INSERT OR IGNORE INTO users(chat_id,username)
    VALUES(?,?)
    '''
    cursor.execute(sql,(chat_id,username))
    connection.commit()
    connection.close()
    print(f'user with {chat_id},{username} added')

def get_user_id_by_chat_id(chat_id):
    connection = sqlite3.connect('translator_bot.db')
    cursor = connection.cursor()
    sql = '''
       SELECT id FROM users WHERE chat_id=?;
        '''
    cursor.execute(sql, (chat_id,))
    result=cursor.fetchone()
    if result is None:
        return None
    return result[0]


def add_translation(language_from,language_to,original,translated,chat_id):
    connection = sqlite3.connect('translator_bot.db')
    cursor = connection.cursor()
    user_id=get_user_id_by_chat_id(chat_id)
    if user_id is None:
        return
    sql = '''
           INSERT INTO translations(language_from,language_to,original,translated,user_id)
           VALUES(?,?,?,?,?);
            '''
    cursor.execute(sql, (language_from,language_to,original,translated,user_id))
    connection.commit()
    connection.close()
    print(f'translation added for {chat_id}')

def get_user_translation(chat_id):
    connection = sqlite3.connect('translator_bot.db')
    cursor = connection.cursor()
    user_id=get_user_id_by_chat_id(chat_id)
    if user_id is None:
        return []
    sql='SELECT * FROM translations WHERE user_id=?;'
    cursor.execute(sql,(user_id,))
    result=cursor.fetchall()
    return result

def delete_user_translation(_id):
    connection = sqlite3.connect('translator_bot.db')
    cursor = connection.cursor()
    sql='DELETE FROM translations where id=?;'
    cursor.execute(sql,(_id,))
    connection.commit()
    connection.close()


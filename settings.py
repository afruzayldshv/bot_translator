from dotenv import load_dotenv
load_dotenv()
import os
import psycopg2
def connection():
    connection=psycopg2.connect(
    host=os.getenv('host'),
    db_name=os.getenv('database'),
    password=os.getenv('password'),
    post=os.getenv('port'),
    user=os.getenv('user')
)
    cursor=connection.cursor()
    return connection,cursor

# import libraries
import psycopg2
from dotenv import load_dotenv
import os

load_dotenv()
DATABASE=os.getenv("DATABASE_URL")


def get_connection():
    return psycopg2.connect(DATABASE)


def init_db():
    conn=get_connection()
    cur=conn.cursor()

    cur.execute("""CREATE TABLE IF NOT EXISTS sessions (
                session_id TEXT PRIMARY KEY,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""")
    
    cur.execute("""CREATE TABLE IF NOT EXISTS messages (
                id SERIAL PRIMARY KEY,
                session_id TEXT,
                role TEXT,
                content TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""")
    
    cur.execute("""CREATE TABLE IF NOT EXISTS documents (
                id SERIAL PRIMARY KEY,
                filename TEXT,
                uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""")
    cur.execute("""CREATE TABLE IF NOT EXISTS users(
                id SERIAL PRIMARY KEY,
                username TEXT UNIQUE,
                email TEXT UNIQUE,
                password TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""")

    conn.commit()
    cur.close()
    conn.close()

def create_session(session_id):
    conn=get_connection()
    cur=conn.cursor()

    cur.execute("""INSERT INTO sessions (session_id) VALUES (%s) ON CONFLICT DO NOTHING""",(session_id,))
    conn.commit()
    cur.close()
    conn.close()

def save_message(session_id, role, content):
    conn=get_connection()
    cur=conn.cursor()

    cur.execute("""INSERT INTO messages (session_id, role, content) VALUES (%s, %s, %s)""",(session_id, role, content))

    conn.commit()
    cur.close()
    conn.close()

def get_chat_history(session_id):
    conn=get_connection()
    cur=conn.cursor()

    cur.execute("""SELECT role, content FROM messages WHERE session_id = %s ORDER BY created_at""",(session_id,))
    message=cur.fetchall()
    cur.close()
    conn.close()
    return message


def save_document(filename):
    conn=get_connection()
    cur=conn.cursor()

    cur.execute("""INSERT INTO documents (filename) VALUES (%s)""",(filename,))
    conn.commit()
    cur.close()
    conn.close()

def create_user(username,email,hashedPassword):
    conn=get_connection()
    cur=conn.cursor()

    cur.execute("INSERT INTO users (username,email,password) VALUES (%s,%s,%s)",(username,email,hashedPassword))

    conn.commit()
    cur.close()
    conn.close()

def get_user_by_email(email):
    # connect DB
    conn=get_connection()
    cur=conn.cursor()

    # execute SELECT query
    cur.execute("""SELECT * FROM users WHERE email=%s""",(email,))
    # fetch one
    result=cur.fetchone()

    # close connection
    cur.close()
    conn.close()
    # return result
    return result
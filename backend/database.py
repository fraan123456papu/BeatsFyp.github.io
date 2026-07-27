import sqlite3
import os
from datetime import datetime

DATABASE_PATH = os.path.join(os.path.dirname(__file__), 'beatsfyp.db')

def get_db_connection():
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS songs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            artist TEXT NOT NULL,
            genre TEXT NOT NULL,
            description TEXT,
            filename TEXT NOT NULL,
            format TEXT NOT NULL,
            file_size INTEGER,
            duration INTEGER,
            upload_date TEXT NOT NULL,
            UNIQUE(filename)
        )
    ''')
    
    conn.commit()
    conn.close()

def add_song(title, artist, genre, description, filename, format, file_size, duration):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    upload_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    cursor.execute('''
        INSERT INTO songs (title, artist, genre, description, filename, format, file_size, duration, upload_date)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (title, artist, genre, description, filename, format, file_size, duration, upload_date))
    
    conn.commit()
    song_id = cursor.lastrowid
    conn.close()
    return song_id

def get_all_songs():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM songs ORDER BY upload_date DESC')
    songs = cursor.fetchall()
    conn.close()
    return songs

def get_song_by_id(song_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM songs WHERE id = ?', (song_id,))
    song = cursor.fetchone()
    conn.close()
    return song

def delete_song(song_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    song = get_song_by_id(song_id)
    if song:
        cursor.execute('DELETE FROM songs WHERE id = ?', (song_id,))
        conn.commit()
        conn.close()
        return song['filename']
    conn.close()
    return None

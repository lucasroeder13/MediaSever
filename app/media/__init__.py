import os 
import sqlite3
from typing import Optional
from random import randint

class MediaService:
    def __init__(self, db_path="media.db", media_path="media"):
        self.db_path = db_path
        self.media_path = media_path
        self.connection = None
        self.cursor = None

    def __enter__(self):
        self.connection = sqlite3.connect(self.db_path)
        self.connection.row_factory = sqlite3.Row  # dict-style rows
        self.cursor = self.connection.cursor()
        self._create_table()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            self.connection.commit()
        else:
            self.connection.rollback()
        self.connection.close()

    def _create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS media (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                name TEXT NOT NULL,
                video_length INTEGER
            )
        """)

    def store_media(self, media_data):
        self.cursor.execute("""
            INSERT INTO media (filename, name, video_length)
            VALUES (?, ?, ?)
        """, (media_data['filename'], media_data['name'], media_data['video_length']))
        

    def fetch_media(self, searchQuery: Optional[str] = None):
        if searchQuery:
            self.cursor.execute("SELECT * FROM media WHERE name LIKE ?", ('%' + searchQuery + '%',))
        else:
            self.cursor.execute("SELECT * FROM media")
        return self.cursor.fetchall()

    def get_media_by_id(self, media_id):
        self.cursor.execute("SELECT * FROM media WHERE id = ?", (media_id,))
        return self.cursor.fetchone() 

    def scan_for_new_media(self):
        for file in os.listdir(self.media_path):
            if not self._is_in_database(file):
                # build the media_data dict (video_length is dummy here)
                media_data = {
                    "filename": file,
                    "name": os.path.splitext(file)[0],
                    "video_length": None
                }
                self.store_media(media_data)
# -*- coding: utf-8 -*-
"""
Created on Sat Mar 14 14:53:04 2026

@author: My Pc
"""

import sqlite3

# connect to database (creates file if not exists)
conn = sqlite3.connect("favorites.db")

cursor = conn.cursor()

# create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS favorites(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    year TEXT,
    rating TEXT
)
""")

conn.commit()


def add_favorite(title, year, rating):
    
    cursor.execute(
        "INSERT INTO favorites(title,year,rating) VALUES(?,?,?)",
        (title, year, rating)
    )
    
    conn.commit()


def get_favorites():
    
    cursor.execute("SELECT * FROM favorites")
    
    return cursor.fetchall()
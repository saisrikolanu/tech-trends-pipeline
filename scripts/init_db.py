import sys
import sqlite3
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


from config import DB_PATH

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # GitHub table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS github_trends (
            id INTEGER PRIMARY KEY,
            repo_name TEXT,
            stars INTEGER,
            language TEXT,
            category TEXT,
            fetched_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Hacker News table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS hackernews_trends (
            id INTEGER PRIMARY KEY,
            title TEXT,
            url TEXT,
            score INTEGER,
            category TEXT,
            fetched_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Stack Overflow table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS stackoverflow_trends (
            id INTEGER PRIMARY KEY,
            tag TEXT,
            question_count INTEGER,
            category TEXT,
            fetched_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()
    print("✓ Database initialized!")

if __name__ == "__main__":
    init_db()

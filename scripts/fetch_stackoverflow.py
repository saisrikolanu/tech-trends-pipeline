import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import requests
import sqlite3
from config import STACKOVERFLOW_API_URL, DB_PATH, TECH_AREAS

def fetch_stackoverflow_trends():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    print("Fetching Stack Overflow...")
    
    try:
        for category, keywords in TECH_AREAS.items():
            for keyword in keywords:
                url = f"{STACKOVERFLOW_API_URL}/tags/{keyword}/info"
                params = {"site": "stackoverflow", "order": "desc", "sort": "popular"}
                
                response = requests.get(url, params=params)
                
                if response.status_code == 200:
                    data = response.json()
                    for tag_info in data.get("items", []):
                        cursor.execute('''
                            INSERT INTO stackoverflow_trends (tag, question_count, category)
                            VALUES (?, ?, ?)
                        ''', (tag_info["name"], tag_info["count"], category))
    except Exception as e:
        print(f"Error fetching Stack Overflow: {e}")
    
    conn.commit()
    conn.close()
    print("✓ Stack Overflow trends fetched!")

if __name__ == "__main__":
    fetch_stackoverflow_trends()

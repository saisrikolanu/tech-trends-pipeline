import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import requests
import sqlite3
from config import HACKERNEWS_API_URL, DB_PATH, TECH_AREAS

def fetch_hackernews_trends():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    print("Fetching Hacker News...")
    
    try:
        top_stories_url = f"{HACKERNEWS_API_URL}/topstories.json"
        response = requests.get(top_stories_url)
        
        if response.status_code == 200:
            story_ids = response.json()[:30]
            
            for story_id in story_ids:
                story_url = f"{HACKERNEWS_API_URL}/item/{story_id}.json"
                story_response = requests.get(story_url)
                
                if story_response.status_code == 200:
                    story = story_response.json()
                    title = story.get("title", "")
                    
                    category = "general"
                    for cat, keywords in TECH_AREAS.items():
                        if any(kw.lower() in title.lower() for kw in keywords):
                            category = cat
                            break
                    
                    cursor.execute('''
                        INSERT INTO hackernews_trends (title, url, score, category)
                        VALUES (?, ?, ?, ?)
                    ''', (title, story.get("url", ""), story.get("score", 0), category))
    except Exception as e:
        print(f"Error fetching Hacker News: {e}")
    
    conn.commit()
    conn.close()
    print("✓ Hacker News trends fetched!")

if __name__ == "__main__":
    fetch_hackernews_trends()

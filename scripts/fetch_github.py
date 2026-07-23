import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import requests
import sqlite3
from config import GITHUB_TOKEN, GITHUB_API_URL, DB_PATH, TECH_AREAS

def fetch_github_trends():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    headers = {"Authorization": f"token {GITHUB_TOKEN}"}
    
    for category, keywords in TECH_AREAS.items():
        print(f"Fetching {category}...")
        for keyword in keywords:
            query = f"language:python stars:>1000 {keyword}"
            url = f"{GITHUB_API_URL}/search/repositories"
            params = {"q": query, "sort": "stars", "order": "desc", "per_page": 5}
            
            try:
                response = requests.get(url, headers=headers, params=params)
                
                if response.status_code == 200:
                    data = response.json()
                    for repo in data.get("items", []):
                        cursor.execute('''
                            INSERT INTO github_trends (repo_name, stars, language, category)
                            VALUES (?, ?, ?, ?)
                        ''', (repo["full_name"], repo["stargazers_count"], repo["language"], category))
            except Exception as e:
                print(f"Error fetching {keyword}: {e}")
    
    conn.commit()
    conn.close()
    print("✓ GitHub trends fetched!")

if __name__ == "__main__":
    fetch_github_trends()

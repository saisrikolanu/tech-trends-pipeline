import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import sqlite3
import pandas as pd
from config import DB_PATH

def analyze_trends():
    conn = sqlite3.connect(DB_PATH)
    
    print("\n=== ANALYSIS RESULTS ===\n")
    
    github_df = pd.read_sql_query(
        "SELECT category, COUNT(*) as count, AVG(stars) as avg_stars FROM github_trends GROUP BY category",
        conn
    )
    print("GitHub Trends by Category:")
    print(github_df)
    
    hackernews_df = pd.read_sql_query(
        "SELECT category, COUNT(*) as count, AVG(score) as avg_score FROM hackernews_trends GROUP BY category",
        conn
    )
    print("\nHacker News Trends by Category:")
    print(hackernews_df)
    
    stackoverflow_df = pd.read_sql_query(
        "SELECT category, COUNT(*) as count, SUM(question_count) as total_questions FROM stackoverflow_trends GROUP BY category",
        conn
    )
    print("\nStack Overflow Trends by Category:")
    print(stackoverflow_df)
    
    conn.close()

if __name__ == "__main__":
    analyze_trends()

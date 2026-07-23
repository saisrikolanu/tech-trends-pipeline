import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import sqlite3
import pandas as pd
from config import DB_PATH

def create_report():
    conn = sqlite3.connect(DB_PATH)
    
    github_df = pd.read_sql_query("SELECT * FROM github_trends ORDER BY stars DESC", conn)
    hackernews_df = pd.read_sql_query("SELECT * FROM hackernews_trends ORDER BY score DESC", conn)
    stackoverflow_df = pd.read_sql_query("SELECT * FROM stackoverflow_trends ORDER BY question_count DESC", conn)
    
    html = """<!DOCTYPE html>
<html>
<head>
    <title>Tech Trends Intelligence Report</title>
    <style>
        body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; margin: 0; padding: 20px; background: #f5f5f5; }
        .container { max-width: 1200px; margin: 0 auto; }
        h1 { color: #1a1a1a; margin-bottom: 10px; }
        .subtitle { color: #666; margin-bottom: 30px; }
        .section { background: white; padding: 25px; margin: 20px 0; border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); }
        table { width: 100%; border-collapse: collapse; }
        th, td { padding: 12px; text-align: left; border-bottom: 1px solid #eee; }
        th { background: #4CAF50; color: white; font-weight: 600; }
        tr:hover { background: #f9f9f9; }
        .category-badge { display: inline-block; padding: 4px 8px; border-radius: 4px; font-size: 12px; font-weight: 600; }
        .ai { background: #e3f2fd; color: #1976d2; }
        .infrastructure { background: #f3e5f5; color: #7b1fa2; }
        .web { background: #e8f5e9; color: #388e3c; }
        .general { background: #fff3e0; color: #f57c00; }
        a { color: #1976d2; text-decoration: none; }
        a:hover { text-decoration: underline; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🔥 Tech Trends Intelligence Report</h1>
        <p class="subtitle">Real-time trends from GitHub, Hacker News & Stack Overflow</p>
        
        <div class="section">
            <h2>📊 Top GitHub Repositories</h2>
            <table>
                <tr><th>Repository</th><th>Stars</th><th>Language</th><th>Category</th></tr>
"""
    
    for _, row in github_df.head(15).iterrows():
        cat = row['category']
        html += f"<tr><td><a href='https://github.com/{row['repo_name']}' target='_blank'>{row['repo_name']}</a></td><td>{row['stars']:,}</td><td>{row['language'] or 'N/A'}</td><td><span class='category-badge {cat}'>{cat}</span></td></tr>"
    
    html += """
            </table>
        </div>
        
        <div class="section">
            <h2>🗣️ Top Hacker News Stories</h2>
            <table>
                <tr><th>Story</th><th>Score</th><th>Category</th></tr>
"""
    
    for _, row in hackernews_df.head(15).iterrows():
        cat = row['category']
        html += f"<tr><td><a href=\"{row['url']}\" target='_blank'>{row['title'][:60]}</a></td><td>{row['score']}</td><td><span class='category-badge {cat}'>{cat}</span></td></tr>"
    
    html += """
            </table>
        </div>
        
        <div class="section">
            <h2>💬 Hot Tags on Stack Overflow</h2>
            <table>
                <tr><th>Tag</th><th>Questions</th><th>Category</th></tr>
"""
    
    for _, row in stackoverflow_df.head(15).iterrows():
        cat = row['category']
        html += f"<tr><td>{row['tag']}</td><td>{row['question_count']:,}</td><td><span class='category-badge {cat}'>{cat}</span></td></tr>"
    
    html += """
            </table>
        </div>
        <p style="text-align: center; color: #999; margin-top: 40px; font-size: 12px;">Report generated automatically. Data updates daily.</p>
    </div>
</body>
</html>
"""
    
    with open("output/report.html", "w") as f:
        f.write(html)
    
    conn.close()
    print("✓ Report generated at output/report.html")

if __name__ == "__main__":
    create_report()

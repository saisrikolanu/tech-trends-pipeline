import os
from dotenv import load_dotenv

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
GITHUB_API_URL = "https://api.github.com"
HACKERNEWS_API_URL = "https://hacker-news.firebaseio.com/v0"
STACKOVERFLOW_API_URL = "https://api.stackexchange.com/2.3"

TECH_AREAS = {
    "ai": ["machine-learning", "deep-learning", "llm", "transformers"],
    "infrastructure": ["kubernetes", "docker", "terraform"],
    "web": ["react", "nextjs", "svelte", "vue"]
}

DB_PATH = "data/trends.db"

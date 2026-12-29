
import os
import re
import requests
import time

API_URL = "https://en.wikipedia.org/w/api.php"

session = requests.Session()
session.headers.update({
    "User-Agent": "RAGChatbot/1.0 (email@example.com)"
})

# Search for articles
def search_articles(query, limit=1000):
    response = session.get(
        API_URL,
        params={
            "action": "query",
            "list": "search",
            "srsearch": query,
            "srlimit": limit,
            "format": "json"
        },
        timeout=30
    )

    response.raise_for_status()

    return [
        item["title"]
        for item in response.json()["query"]["search"]
    ]

# Retrieve article content
def get_article(title):
    response = session.get(
        API_URL,
        params={
            "action": "query",
            "prop": "extracts",
            "explaintext": 1,
            "titles": title,
            "format": "json"
        },
        timeout=30
    )

    response.raise_for_status()

    pages = response.json()["query"]["pages"]
    page = next(iter(pages.values()))

    return page["title"], page.get("extract", "")

# Directory to store articles
output_dir = "all_articles"
os.makedirs(output_dir, exist_ok=True)

# Sanitize filenames
def sanitize_filename(filename):
    return re.sub(r'[\\/:*?"<>| ]', '_', filename)

# Search Wikipedia
search_results = search_articles("Human Rights", 500)

print(f"Found {len(search_results)} articles.")

# Download and save articles
for article in search_results:
    try:
        title, content = get_article(article)

        if not content.strip():
            print(f"Empty article: {title}")
            continue

        sanitized_title = sanitize_filename(title)
        file_path = os.path.join(output_dir, f"{sanitized_title}.txt")

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)

        print(f"Article '{title}' saved.")

        time.sleep(0.5)

    except Exception as e:
        print(f"Error with article '{article}': {e}")

print(f"Articles saved in '{output_dir}'.")

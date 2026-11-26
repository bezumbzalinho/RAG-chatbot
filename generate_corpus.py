import os
import re
import time
import requests


def sanitize_filename(input_string):
    return re.sub(r'[^a-zA-Z0-9]', '_', input_string)


def generate_corpus(
    search_term="human rights",
    num_articles=1000,
    output_dir="all_articles"
):
    os.makedirs(output_dir, exist_ok=True)

    session = requests.Session()

    # Identify ourselves to the Wikipedia API
    session.headers.update({
        "User-Agent": "RAGCorpusGenerator/1.0 (Python requests)"
    })

    base_url = "https://en.wikipedia.org/w/api.php"

    articles = []

    # Search Wikipedia
    search_params = {
        "action": "query",
        "list": "search",
        "srsearch": search_term,
        "srlimit": num_articles,
        "format": "json"
    }

    try:
        response = session.get(
            base_url,
            params=search_params,
            timeout=50
        )
        response.raise_for_status()

        search_results = response.json()["query"]["search"]

    except (requests.RequestException, ValueError, KeyError) as e:
        print(f"Error searching Wikipedia: {e}")
        return

    # Retrieve article content
    for i, result in enumerate(search_results, 1):

        title = result["title"]

        try:
            page_params = {
                "action": "query",
                "prop": "extracts",
                "explaintext": True,
                "titles": title,
                "format": "json"
            }

            response = session.get(
                base_url,
                params=page_params,
                timeout=30
            )
            response.raise_for_status()

            pages = response.json()["query"]["pages"]

            page = next(iter(pages.values()))
            content = page.get("extract", "")

            if not content:
                print(f"Skipping empty article: {title}")
                continue

            articles.append((title, content))

            # Save article
            sanitized = sanitize_filename(title)
            filename = f"{sanitized}.txt"
            filepath = os.path.join(output_dir, filename)

            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)

            print(f"[{i}/{len(search_results)}] Saved: {title}")

            # Avoid sending requests too frequently
            time.sleep(10) if i % 10 == 0 else time.sleep(1)

        except (requests.RequestException, ValueError, KeyError) as e:
            print(f"Error processing '{title}': {e}")
            continue

    print(f"\nCompleted! Saved {len(articles)} articles!")


if __name__ == "__main__":
    generate_corpus()
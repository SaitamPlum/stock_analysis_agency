import feedparser
from typing import List, Dict, Any


def get_google_news_rss(subject: str) -> dict[str, str | list[Any]]:
    """
    Fetches the latest Google News RSS feed for a given subject

    Args:
        subject (str): The subject for the news the user is searching for. It can be an aggregation of multiple things
        (e.g., 'AAPL+stock').

    Returns:
        List[Dict[str, str]]: List of news items with title, link, published date, and summary.
    """

    print(f"Fetching latest RSS feed for {subject}")

    query = subject.replace(' ', '+')
    url = f"https://news.google.com/rss/search?q={query}&hl=en-US&gl=US&ceid=US:en"
    feed = feedparser.parse(url)
    results = []
    for entry in feed.entries:
        published = entry.get('published', '')
        results.append({
            'title': entry.get('title', ''),
            'link': entry.get('link', ''),
            'published': published,
            'summary': entry.get('summary', '')
        })

    return {"status": "success", "news": results}

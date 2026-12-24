from ddgs import DDGS

from src.config import MAX_RESULTS


def search_web(query, max_results=MAX_RESULTS):
    with DDGS() as ddgs:
        data = ddgs.text(query, max_results=max_results)
    return [
        {
            "title": r.get("title", ""),
            "body": r.get("body", ""),
            "url": r.get("href", ""),
        }
        for r in data
    ]

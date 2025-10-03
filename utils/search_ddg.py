# utils/search_ddg.py
from ddgs import DDGS

def search_duckduckgo(query, max_results=5):
    """Search DuckDuckGo using ddgs package."""
    results_list = []
    with DDGS() as ddgs:
        results = ddgs.text(query, max_results=max_results)
        for r in results:
            results_list.append({
                "title": r.get("title"),
                "url": r.get("url"),
                "description": r.get("body")
            })
    return results_list

# Example usage:
# if __name__ == "__main__":
#     for res in search_duckduckgo("Python programming"):
#         print(res)

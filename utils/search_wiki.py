# utils/search_wiki.py
import wikipedia

def search_wikipedia(query, sentences=2):
    """Search Wikipedia summary for a query."""
    try:
        summary = wikipedia.summary(query, sentences=sentences)
        return summary
    except wikipedia.exceptions.DisambiguationError as e:
        return f"DisambiguationError: {e.options}"
    except wikipedia.exceptions.PageError:
        return "Page not found"
    except Exception as e:
        return str(e)



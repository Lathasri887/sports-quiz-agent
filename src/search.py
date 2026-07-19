from ddgs import DDGS


def get_live_news_context(sport_name: str, max_results: int = 3):
    query = f"{sport_name} latest sports news"

    snippets = []

    try:
        with DDGS() as ddgs:
            results = ddgs.text(query, max_results=max_results)

            for i, result in enumerate(results, start=1):
                snippets.append(
                    f"Result {i}\n"
                    f"Title: {result.get('title','')}\n"
                    f"Summary: {result.get('body','')}\n"
                )

    except Exception as e:
        return f"Search Error: {e}"

    if not snippets:
        return "No recent news found."

    return "\n".join(snippets)
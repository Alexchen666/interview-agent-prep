import os

from tavily import TavilyClient


def search_company(company_name: str) -> str:
    """Search for company culture, news, and interview patterns."""
    client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
    queries = [
        f"{company_name} company culture engineering team",
        f"{company_name} interview process forward deployed engineer",
        f"{company_name} AI products recent news 2026",
    ]
    results = []
    for query in queries:
        response = client.search(query, max_results=3)
        for r in response["results"]:
            results.append(f"[{r['title']}]\n{r['content']}")

    return "\n\n---\n\n".join(results)

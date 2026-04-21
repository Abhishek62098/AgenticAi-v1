from vectorDb import get_collection
from ddgs import DDGS

def _search_duckduckgo(question: str, max_results: int = 5) -> str:
    """Search DuckDuckGo and format the results as context."""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(question, max_results=max_results))

        if not results:
            return ""

        formatted_results = []
        for result in results:
            title = result.get("title", "Untitled result")
            body = result.get("body", "")
            href = result.get("href") or result.get("url") or ""

            result_text = f"{title}\n{body}".strip()
            if href:
                result_text = f"{result_text}\n{href}"

            formatted_results.append(result_text)

        return "\n\n".join(formatted_results)
    except ImportError:
        return ""
    except Exception as e:
        return f"Error performing DuckDuckGo search: {str(e)}"

def retrieve_documents(question: str, top_k: int = 3) -> str:
    """Retrieve relevant documents from the vector DB and DuckDuckGo."""
    try:
        sections = []

        collection = get_collection()

        if collection:
            results = collection.query(query_texts=[question], n_results=top_k)

            if results and results.get("documents"):
                pdf_context = "\n\n".join(
                    [doc for docs in results["documents"] for doc in docs if doc]
                )
                if pdf_context.strip():
                    sections.append(f"PDF Context:\n{pdf_context}")

        duckduckgo_context = _search_duckduckgo(question)
        if duckduckgo_context and not duckduckgo_context.startswith("Error performing DuckDuckGo search"):
            sections.append(f"DuckDuckGo Search Results:\n{duckduckgo_context}")

        if sections:
            return "\n\n".join(sections)

        if not collection:
            return "Vector database not initialized and DuckDuckGo search returned no results."

        return "No relevant documents or web results found."
    except Exception as e:
        return f"Error retrieving documents: {str(e)}"

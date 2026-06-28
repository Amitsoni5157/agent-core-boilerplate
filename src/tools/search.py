from duckduckgo_search import DDGS
from src.utils.logger import logger

def competitor_web_search(query: str) -> str:
    """
    Performs a live query on the web using the DuckDuckGo search engine infrastructure.
    Aggregates and formats the top 3 results into a contextual string block.
    """
    try:
        logger.info(f"Executing external web search matrix for query: '{query}'")
        
        with DDGS() as ddgs:
            results = [r for r in ddgs.text(query, max_results=3)]
            
            if not results:
                logger.warning(f"Web search executed successfully but returned zero indices for: '{query}'")
                return "No competitor data or pricing configurations found on the live web matrix."

            formatted_results = []
            for item in results:
                title = item.get("title", "No Title Available")
                link = item.get("href", "No Link Available")
                snippet = item.get("body", "No Text Body Snippet Available")
                
                formatted_results.append(
                    f"Title: {title}\nSource Link: {link}\nData Payload: {snippet}\n---"
                )
            
            logger.info(f"Successfully processed {len(results)} web search nodes.")
            return "\n".join(formatted_results)

    except Exception as e:
        logger.error(f"Critical execution failure inside Web Search Tool pipeline: {str(e)}")
        return f"Tool Execution Interrupted: Unable to fetch live web data due to error: {str(e)}"
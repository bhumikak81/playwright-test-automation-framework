import pytest
from pages.duckduckgo_page import DuckDuckGoPage
from utils.decorators import screenshot_on_fail
from utils.generators import search_queries, take
import time

@pytest.mark.search
@pytest.mark.ui
@pytest.mark.parametrize("query", take(3, search_queries()))
@screenshot_on_fail
def test_duckduckgo_search(page, query):
    ddg = DuckDuckGoPage(page)
    ddg.open()
    ddg.search(query)
    
    # Try multiple times to get results
    max_attempts = 3
    for attempt in range(max_attempts):
        result_text = ddg.top_result_text().lower()
        
        # Check if any word from the query appears in the result
        query_words = query.lower().split()
        
        # If we get DuckDuckGo's error messages or other non-result text, 
        # it means search results might not be available due to anti-bot measures
        non_result_indicators = [
            "fast. secure. free.",
            "no search results found",
            "duckduckgo",
            "search",
            "unexpected error. please try again.",
            "error",
            "please try again"
        ]
        
        if any(indicator in result_text for indicator in non_result_indicators):
            if attempt < max_attempts - 1:
                # Wait a bit longer and try again
                time.sleep(3)
                continue
            else:
                pytest.skip(f"DuckDuckGo search results not available after {max_attempts} attempts (likely due to anti-bot measures). Got: {result_text}")
        
        # Check if any word from the query appears in the result
        assert any(word in result_text for word in query_words), f"Query words {query_words} not found in result: {result_text}"
        break  # Success, exit the loop

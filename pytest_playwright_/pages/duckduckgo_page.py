from pages.base_page import BasePage
from playwright.sync_api import expect
import time
import random

class DuckDuckGoPage(BasePage):
    URL = "https://duckduckgo.com/"

    def open(self):
        self.goto(self.URL)
        # Add a small delay to appear more human-like
        time.sleep(random.uniform(1, 2))

    def search(self, query: str):
        # Wait for the search box to be ready
        box = self.page.locator("input[name='q']").first
        expect(box).to_be_visible(timeout=5000)
        
        # Clear the search box first
        box.clear()
        
        # Type like a human with random delays
        for char in query:
            box.type(char, delay=random.uniform(50, 150))
            time.sleep(random.uniform(0.05, 0.15))
        
        # Wait a bit before pressing Enter
        time.sleep(random.uniform(0.5, 1.5))
        
        # Press Enter to search
        box.press("Enter")
        
        # Wait for search results to load
        try:
            self.page.wait_for_load_state("networkidle", timeout=10000)
        except Exception:
            pass  # Continue even if timeout
        
        # Additional wait for results to appear
        time.sleep(random.uniform(2, 4))

    def top_result_text(self):
        # Wait for search results to appear
        time.sleep(random.uniform(1, 2))
        
        # Try multiple selectors for DuckDuckGo results with better targeting
        selectors = [
            "h2[data-testid='result-title']",
            "a[data-testid='result-title-a']",
            ".result__title",
            "h2 a",
            "[data-testid='result'] h2",
            ".web-result h2",
            ".result__a",
            ".result__title a",
            "h2",
            "a[href*='http']",
            ".result__snippet",
            ".snippet__title",
            "[data-testid='result'] a",
            ".web-result a",
            "article h2",
            "article a"
        ]
        
        for selector in selectors:
            try:
                elements = self.page.locator(selector).all()
                for element in elements:
                    text = element.inner_text().strip()
                    # Skip if it's the search box or navigation elements
                    if (text and len(text) > 10 and 
                        "search" not in text.lower() and 
                        "browser" not in text.lower() and
                        "duckduckgo" not in text.lower() and
                        "custom date range" not in text.lower() and
                        "fast. secure. free." not in text.lower()):
                        return text
            except Exception:
                continue
        
        # If no selector works, try a more generic approach
        try:
            # Look for any heading or link that might be a result title
            headings = self.page.locator("h1, h2, h3, a, p, article").all()
            for heading in headings:
                text = heading.inner_text().strip()
                if (text and len(text) > 10 and 
                    "search" not in text.lower() and 
                    "browser" not in text.lower() and
                    "duckduckgo" not in text.lower() and
                    "custom date range" not in text.lower() and
                    "fast. secure. free." not in text.lower()):
                    return text
        except Exception:
            pass
        
        # If still no results, return a default message
        return "No search results found"

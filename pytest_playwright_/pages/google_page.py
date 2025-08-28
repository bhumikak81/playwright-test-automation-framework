from pages.base_page import BasePage
from playwright.sync_api import expect
import time
import random

class GooglePage(BasePage):
    URL = "https://www.google.com/"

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
        
        # Try multiple selectors for Google results
        selectors = [
            "h3",
            ".LC20lb",
            "[data-testid='result-title']",
            "h3 a",
            ".g h3",
            ".rc h3",
            ".r h3"
        ]
        
        for selector in selectors:
            try:
                elements = self.page.locator(selector).all()
                for element in elements:
                    text = element.inner_text().strip()
                    # Skip if it's the search box or navigation elements
                    if (text and len(text) > 5 and 
                        "search" not in text.lower() and 
                        "google" not in text.lower()):
                        return text
            except Exception:
                continue
        
        # If no selector works, try a more generic approach
        try:
            # Look for any heading that might be a result title
            headings = self.page.locator("h1, h2, h3, a").all()
            for heading in headings:
                text = heading.inner_text().strip()
                if (text and len(text) > 5 and 
                    "search" not in text.lower() and 
                    "google" not in text.lower()):
                    return text
        except Exception:
            pass
        
        # If still no results, return a default message
        return "No search results found"

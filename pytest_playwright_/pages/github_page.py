from playwright.sync_api import expect
from utils.decorators import measure_time

class GitHubPage:
    URL = "https://github.com/"

    def __init__(self, page):
        self.page = page

    @measure_time
    def open(self):
        self.page.goto(self.URL)

    def search(self, query: str):
        # Wait for page to load with a reasonable timeout
        try:
            self.page.wait_for_load_state("domcontentloaded", timeout=10000)
        except Exception:
            pass  # Continue even if timeout
        
        # Try multiple approaches to find and use the search box
        search_selectors = [
            "input[placeholder='Search']",
            "input[name='q']",
            "input[aria-label='Search']",
            "input[data-testid='search-input']",
            "input[type='search']"
        ]
        
        box = None
        for selector in search_selectors:
            try:
                elements = self.page.locator(selector).all()
                if elements:
                    box = elements[0]
                    if box.is_visible():
                        break
            except Exception:
                continue
        
        if not box:
            # If no search box found, try clicking the search button first
            search_buttons = [
                "button[aria-label='Search or jump to…']",
                "button[aria-label='Search']",
                "[data-testid='search-button']"
            ]
            
            for btn_selector in search_buttons:
                try:
                    btn = self.page.locator(btn_selector).first
                    if btn.is_visible():
                        btn.click()
                        self.page.wait_for_timeout(1000)
                        break
                except Exception:
                    continue
            
            # Try to find search box again after clicking
            for selector in search_selectors:
                try:
                    elements = self.page.locator(selector).all()
                    if elements:
                        box = elements[0]
                        if box.is_visible():
                            break
                except Exception:
                    continue
        
        if not box:
            raise Exception("Could not find GitHub search box")
        
        # Fill and submit the search
        box.clear()
        box.fill(query)
        box.press("Enter")
        
        # Wait for search results with a reasonable timeout
        try:
            self.page.wait_for_load_state("domcontentloaded", timeout=10000)
        except Exception:
            pass  # Continue even if timeout

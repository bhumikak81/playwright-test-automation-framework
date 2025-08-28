from playwright.sync_api import Page, expect
from utils.decorators import retry, measure_time
from utils.retry_utils import smart_retry, wait_for_element_with_retry, human_like_delay
from typing import Optional, Any
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.logger = logging.getLogger(self.__class__.__name__)

    @measure_time
    @smart_retry(max_attempts=3, delay=1.0)
    def goto(self, url: str):
        """Navigate to URL with retry logic."""
        self.logger.info(f"Navigating to: {url}")
        self.page.goto(url)
        self.page.wait_for_load_state("domcontentloaded")

    def locator(self, sel: str):
        """Get element locator."""
        return self.page.locator(sel)

    def expect_url_contains(self, fragment: str):
        """Expect URL to contain specific fragment."""
        expect(self.page).to_have_url(lambda u: fragment in u)

    def wait_for_element(self, selector: str, timeout: int = 10000) -> Optional[Any]:
        """Wait for element with retry logic."""
        return wait_for_element_with_retry(self.page, selector, timeout)

    def click_element(self, selector: str, timeout: int = 5000):
        """Click element with retry logic."""
        element = self.wait_for_element(selector, timeout)
        if element:
            element.click()
            human_like_delay()
        else:
            raise Exception(f"Element not found: {selector}")

    def fill_element(self, selector: str, text: str, timeout: int = 5000):
        """Fill element with text."""
        element = self.wait_for_element(selector, timeout)
        if element:
            element.clear()
            element.fill(text)
            human_like_delay()
        else:
            raise Exception(f"Element not found: {selector}")

    def get_text(self, selector: str, timeout: int = 5000) -> str:
        """Get text from element."""
        element = self.wait_for_element(selector, timeout)
        if element:
            return element.inner_text()
        raise Exception(f"Element not found: {selector}")

    def is_element_visible(self, selector: str, timeout: int = 5000) -> bool:
        """Check if element is visible."""
        try:
            element = self.wait_for_element(selector, timeout)
            return element is not None and element.is_visible()
        except Exception:
            return False

    def take_screenshot(self, name: str = "screenshot"):
        """Take screenshot with timestamp."""
        import datetime
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"reports/screenshots/{name}_{timestamp}.png"
        self.page.screenshot(path=filename, full_page=True)
        self.logger.info(f"Screenshot saved: {filename}")
        return filename

    def wait_for_page_load(self, timeout: int = 30000):
        """Wait for page to fully load."""
        self.page.wait_for_load_state("networkidle", timeout=timeout)

    def scroll_to_element(self, selector: str):
        """Scroll to element."""
        element = self.page.locator(selector).first
        element.scroll_into_view_if_needed()

    def get_page_title(self) -> str:
        """Get page title."""
        return self.page.title()

    def get_page_url(self) -> str:
        """Get current page URL."""
        return self.page.url

from playwright.sync_api import expect
from pages.base_page import BasePage

class WikipediaPage(BasePage):
    def open(self):
        self.goto("https://www.wikipedia.org/")

    def search(self, query):
        self.locator("input[name=search]").fill(query)
        self.locator("button[type=submit]").click()

    def first_heading(self):
        h = self.locator("#firstHeading")
        expect(h).to_be_visible()
        return h.inner_text()

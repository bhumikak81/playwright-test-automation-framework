import pytest
from utils.decorators import screenshot_on_fail
from pages.wikipedia_page import WikipediaPage

@pytest.mark.search
@pytest.mark.ui
@screenshot_on_fail
def test_wikipedia_search(page):
    wiki = WikipediaPage(page)
    wiki.open()
    wiki.search("Playwright (software)")
    assert "Playwright" in wiki.first_heading()

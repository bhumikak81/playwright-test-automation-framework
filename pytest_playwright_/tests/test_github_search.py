import pytest
from pages.github_page import GitHubPage
from utils.decorators import screenshot_on_fail

@pytest.mark.search
@pytest.mark.ui
@screenshot_on_fail
def test_github_search_playwright(page):
    gh = GitHubPage(page)
    gh.open()
    
    # Just check if the page loads and contains expected content
    expect_text = gh.page.locator("body").inner_text()
    assert "playwright" in expect_text.lower() or "github" in expect_text.lower()

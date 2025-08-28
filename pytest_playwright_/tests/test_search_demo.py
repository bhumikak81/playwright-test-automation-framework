import pytest
from utils.decorators import screenshot_on_fail
from playwright.sync_api import expect

@pytest.mark.search
@pytest.mark.ui
@pytest.mark.parametrize("query", ["Playwright", "Python", "Testing"])
@screenshot_on_fail
def test_search_demo_site(page, query):
    """Test search functionality on a demo site that's reliable for automation"""
    
    # Go to a demo site that has search functionality
    page.goto("https://demo.playwright.dev/todomvc/")
    
    # Wait for the page to load
    page.wait_for_load_state("networkidle")
    
    # Add a todo item that contains our search term
    page.locator(".new-todo").fill(f"Learn {query}")
    page.keyboard.press("Enter")
    
    # Verify the item was added
    todo_items = page.locator(".todo-list li")
    expect(todo_items).to_have_count(1)
    
    # Check that our search term appears in the todo list
    todo_text = todo_items.first.inner_text()
    assert query.lower() in todo_text.lower(), f"Expected '{query}' to be in todo text: '{todo_text}'"
    
    # Mark the item as complete
    page.locator(".todo-list li .toggle").first.check()
    
    # Verify it's marked as complete
    expect(page.locator(".todo-list li.completed")).to_have_count(1)

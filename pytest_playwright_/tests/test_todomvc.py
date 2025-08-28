import pytest
from utils.decorators import screenshot_on_fail
from utils.data_generators import todo_items
from playwright.sync_api import expect

@pytest.mark.ui
@pytest.mark.regression
@screenshot_on_fail
def test_todomvc_add_and_complete(page):
    page.goto("https://demo.playwright.dev/todomvc/")
    for item in todo_items():
        page.locator(".new-todo").fill(item)
        page.keyboard.press("Enter")
    items = page.locator(".todo-list li")
    expect(items).to_have_count(3)
    page.locator(".todo-list li .toggle").first.check()
    page.get_by_role("link", name="Active").click()
    expect(page.locator(".todo-list li")).to_have_count(2)

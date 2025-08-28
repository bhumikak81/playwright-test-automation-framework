import pytest
from utils.decorators import screenshot_on_fail
from pages.login_page import LoginPage

@pytest.mark.ui
@pytest.mark.smoke
@screenshot_on_fail
def test_valid_login(page, config):
    base_url = config.get("base_url", "https://the-internet.herokuapp.com")
    login = LoginPage(page)
    login.open(base_url)
    login.login(config["username"], config["password"])
    assert "You logged into a secure area!" in login.success_message()

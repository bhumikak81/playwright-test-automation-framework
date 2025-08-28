from playwright.sync_api import expect
from pages.base_page import BasePage

class LoginPage(BasePage):
    def open(self, base_url: str):
        self.goto(base_url.rstrip('/') + '/login')

    def login(self, username, password):
        self.locator('#username').fill(username)
        self.locator('#password').fill(password)
        self.locator('button[type=submit]').click()

    def success_message(self):
        msg = self.locator('#flash')
        expect(msg).to_be_visible()
        return msg.inner_text()

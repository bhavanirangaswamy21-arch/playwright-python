from pages.base_page import BasePage
from utils.config import BASE_URL

class LoginPage(BasePage):

    USERNAME_INPUT = "#user-name"
    PASSWORD_INPUT = "#password"
    LOGIN_BUTTON = "#login-button"

    def load(self):
        self.page.goto(BASE_URL)

    def login(self, username, password):

        self.fill(self.USERNAME_INPUT, username)
        self.fill(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
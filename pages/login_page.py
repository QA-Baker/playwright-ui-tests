from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "https://360core-qa8.hqa360.com/"

    def __init__(self, page):
        super().__init__(page)

        self.username_input = page.get_by_role("textbox", name="User Name")
        self.password_input = page.get_by_role("textbox", name="Password")
        self.sign_in_button = page.get_by_role("link", name="Sign in")

    def open(self):
        self.page.goto(self.URL)

    def login(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.click(self.sign_in_button)

    def login_form_should_disappear(self):
        self.should_not_be_visible(self.username_input)

    def sign_in_button_should_be_visible(self):
        self.should_be_visible(self.sign_in_button)

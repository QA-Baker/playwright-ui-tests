from pages.base_page import BasePage


class UserMenu(BasePage):
    def __init__(self, page):
        super().__init__(page)

        self.user_name = page.locator(
            'span.text',
            has_text=","
        )
        self.menu_popup = page.get_by_role("link", name="Sarah Mitchell, NSL")
        self.logout_button = page.get_by_text("Log Out")

    def user_name_should_be_visible(self):
        self.should_be_visible(self.user_name)

    def logout(self):
        self.click(self.user_name)
        self.should_be_visible(self.menu_popup)
        self.click(self.logout_button)

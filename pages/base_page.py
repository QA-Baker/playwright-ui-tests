from playwright.sync_api import expect


class BasePage:
    def __init__(self, page):
        self.page = page

    def click(self, locator, description: str = ""):
        expect(locator).to_be_visible()
        locator.click()

    def should_be_visible(self, locator, description: str = ""):
        expect(locator).to_be_visible()

    def should_not_be_visible(self, locator, description: str = ""):
        expect(locator).not_to_be_visible()

import allure
from pages.login_page import LoginPage
from pages.user_menu import UserMenu
from config.settings import ADMIN_LOGIN, ADMIN_PASSWORD


@allure.title("Login and Logout flow")
@allure.description("Verify that user can login and logout successfully")
@allure.severity(allure.severity_level.CRITICAL)
def test_login_and_logout(page):
    login_page = LoginPage(page)
    user_menu = UserMenu(page)

    with allure.step("Open login page"):
        login_page.open()

    with allure.step("Login as admin"):
        login_page.login(ADMIN_LOGIN, ADMIN_PASSWORD)

    with allure.step("Verify login successful"):
        login_page.login_form_should_disappear()
        user_menu.user_name_should_be_visible()

    with allure.step("Logout"):
        user_menu.logout()

    with allure.step("Verify return to login page"):
        login_page.sign_in_button_should_be_visible()

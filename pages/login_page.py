import allure

from locators.locators import LoginPageLocators
from pages.base_page import BasePage
from urls import LOGIN_URL


class LoginPage(BasePage):

    @allure.step('Открыть страницу логина')
    def open_login_page(self):
        self.open_url(LOGIN_URL)

    @allure.step('Кликнуть на ссылку восстановления пароля')
    def click_restore_password_link(self):
        self.click_element(LoginPageLocators.RESTORE_PASSWORD_LINK)

    @allure.step('Войти в аккаунт')
    def login(self, email, password):
        self.set_text(LoginPageLocators.EMAIL_INPUT, email)
        self.set_text(LoginPageLocators.PASSWORD_INPUT, password)
        self.click_element(LoginPageLocators.LOGIN_BUTTON)
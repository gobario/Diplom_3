import allure

from locators.locators import ForgotPasswordPageLocators
from pages.base_page import BasePage


class ForgotPasswordPage(BasePage):

    @allure.step('Ввести email для восстановления пароля')
    def set_email(self, email):
        self.set_text(ForgotPasswordPageLocators.EMAIL_INPUT, email)

    @allure.step('Кликнуть кнопку восстановления')
    def click_restore_button(self):
        self.click_element(ForgotPasswordPageLocators.RESTORE_BUTTON)
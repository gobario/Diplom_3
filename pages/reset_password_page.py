import allure

from locators.locators import ResetPasswordPageLocators
from pages.base_page import BasePage


class ResetPasswordPage(BasePage):

    @allure.step('Кликнуть на кнопку показать/скрыть пароль')
    def click_show_password_button(self):
        self.click_element(ResetPasswordPageLocators.SHOW_PASSWORD_BUTTON)

    @allure.step('Проверить, что поле пароля активно')
    def is_password_field_active(self):
        return self.is_element_visible(ResetPasswordPageLocators.ACTIVE_PASSWORD_FIELD)
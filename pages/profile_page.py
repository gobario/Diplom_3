import allure

from locators.locators import ProfilePageLocators
from pages.base_page import BasePage


class ProfilePage(BasePage):

    @allure.step('Кликнуть на Историю заказов')
    def click_order_history_link(self):
        self.click_element(ProfilePageLocators.ORDER_HISTORY_LINK)

    @allure.step('Кликнуть на Выход')
    def click_logout_button(self):
        self.click_element(ProfilePageLocators.LOGOUT_BUTTON)

    @allure.step('Получить номер первого заказа в истории')
    def get_first_history_order_number(self):
        order_text = self.wait_for_element_visible(ProfilePageLocators.FIRST_HISTORY_ORDER).text
        return str(int(order_text.split('\n')[0].replace('#', '')))
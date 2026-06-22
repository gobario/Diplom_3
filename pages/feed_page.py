import allure

from locators.locators import FeedPageLocators
from pages.base_page import BasePage
from urls import FEED_URL
from selenium.webdriver.support.wait import WebDriverWait


class FeedPage(BasePage):

    @allure.step('Открыть ленту заказов')
    def open_feed_page(self):
        self.open_url(FEED_URL)

    @allure.step('Кликнуть на первый заказ в ленте')
    def click_first_order(self):
        self.click_element(FeedPageLocators.FIRST_ORDER)

    @allure.step('Проверить, что окно деталей заказа открыто')
    def is_order_modal_opened(self):
        return self.is_element_visible(FeedPageLocators.ORDER_MODAL)

    @allure.step('Получить значение счётчика Выполнено за всё время')
    def get_total_counter_value(self):
        return int(self.wait_for_element_visible(FeedPageLocators.TOTAL_COUNTER).text)

    @allure.step('Получить значение счётчика Выполнено за сегодня')
    def get_today_counter_value(self):
        return int(self.wait_for_element_visible(FeedPageLocators.TODAY_COUNTER).text)

    @allure.step('Получить номера заказов в работе')
    def get_in_progress_order_numbers(self):
        elements = self.driver.find_elements(*FeedPageLocators.IN_PROGRESS_ORDER_NUMBERS)
        return [element.text for element in elements]
    
    @allure.step('Получить номера заказов из ленты')
    def get_order_numbers(self):
        self.wait_for_element_visible(FeedPageLocators.ORDER_CARDS)
        elements = self.driver.find_elements(*FeedPageLocators.ORDER_CARDS)

        return [str(int(element.text.split('\n')[0].replace('#', ''))) for element in elements]
    
    @allure.step('Дождаться увеличения счётчика Выполнено за сегодня')
    def wait_for_today_counter_increases(self, before_counter):
        WebDriverWait(self.driver, self.WAIT_TIME).until(
            lambda driver: self.get_today_counter_value() > before_counter
        )

    @allure.step('Дождаться появления номера заказа в ленте')
    def wait_for_order_number_in_feed(self, order_number):
        WebDriverWait(self.driver, self.WAIT_TIME).until(
            lambda driver: order_number in self.get_order_numbers()
        )
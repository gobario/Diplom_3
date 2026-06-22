import allure

from locators.locators import HeaderLocators, MainPageLocators
from pages.base_page import BasePage
from urls import BASE_URL


class MainPage(BasePage):

    @allure.step('Открыть главную страницу')
    def open_main_page(self):
        self.open_url(BASE_URL)

    @allure.step('Кликнуть на Конструктор')
    def click_constructor_link(self):
        self.click_element(HeaderLocators.CONSTRUCTOR_LINK)

    @allure.step('Кликнуть на Ленту заказов')
    def click_order_feed_link(self):
        self.click_element(HeaderLocators.ORDER_FEED_LINK)

    @allure.step('Кликнуть на Личный Кабинет')
    def click_personal_account_link(self):
        self.click_element(HeaderLocators.PERSONAL_ACCOUNT_LINK)

    @allure.step('Кликнуть на кнопку Войти в аккаунт')
    def click_login_to_account_button(self):
        self.click_element(MainPageLocators.LOGIN_TO_ACCOUNT_BUTTON)

    @allure.step('Дождаться кнопки Оформить заказ')
    def wait_for_create_order_button(self):
        self.wait_for_element_visible(MainPageLocators.CREATE_ORDER_BUTTON)

    @allure.step('Кликнуть на первый ингредиент')
    def click_first_ingredient(self):
        self.click_element(MainPageLocators.FIRST_INGREDIENT)

    @allure.step('Закрыть модальное окно')
    def close_modal(self):
        self.click_element(MainPageLocators.MODAL_CLOSE_BUTTON)

    @allure.step('Проверить, что модальное окно открыто')
    def is_modal_opened(self):
        return self.is_element_visible(MainPageLocators.MODAL)

    @allure.step('Получить значение счётчика первого ингредиента')
    def get_first_ingredient_counter_value(self):
        return int(self.wait_for_element_visible(MainPageLocators.FIRST_INGREDIENT_COUNTER).text)

    @allure.step('Добавить первый ингредиент в заказ')
    def add_first_ingredient_to_order(self):
        ingredient = self.wait_for_element_visible(MainPageLocators.FIRST_INGREDIENT)
        basket = self.wait_for_element_visible(MainPageLocators.CONSTRUCTOR_BASKET)
        self.driver.execute_script(
            """
            const dataTransfer = new DataTransfer();
            arguments[0].dispatchEvent(new DragEvent('dragstart', {bubbles: true, dataTransfer}));
            arguments[1].dispatchEvent(new DragEvent('drop', {bubbles: true, dataTransfer}));
            arguments[0].dispatchEvent(new DragEvent('dragend', {bubbles: true, dataTransfer}));
            """,
            ingredient,
            basket
        )

    @allure.step('Кликнуть на кнопку Оформить заказ')
    def click_create_order_button(self):
        self.click_element(MainPageLocators.CREATE_ORDER_BUTTON)

    @allure.step('Получить номер заказа из модального окна')
    def get_order_number_from_modal(self):
        return self.wait_for_element_visible(MainPageLocators.ORDER_NUMBER_MODAL).text
    
    @allure.step('Проверить, что модальное окно закрыто')
    def is_modal_closed(self):
        return self.is_element_not_visible(MainPageLocators.MODAL)
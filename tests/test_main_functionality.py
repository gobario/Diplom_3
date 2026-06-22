import allure

from pages.feed_page import FeedPage
from pages.login_page import LoginPage
from pages.main_page import MainPage
from urls import BASE_URL, FEED_URL


@allure.suite('Основной функционал')
class TestMainFunctionality:

    @allure.title('Переход по клику на Конструктор')
    def test_go_to_constructor_page(self, driver):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)

        feed_page.open_feed_page()
        main_page.click_constructor_link()

        main_page.wait_for_url_contains(BASE_URL)

        assert BASE_URL in main_page.get_current_url()

    @allure.title('Переход по клику на Ленту заказов')
    def test_go_to_feed_page(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.click_order_feed_link()

        main_page.wait_for_url_contains('/feed')

        assert FEED_URL in main_page.get_current_url()

    @allure.title('Открывается окно с деталями ингредиента')
    def test_ingredient_modal_opens(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.click_first_ingredient()

        assert main_page.is_modal_opened()

    @allure.title('Модальное окно закрывается по крестику')
    def test_modal_closes_by_close_button(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.click_first_ingredient()
        main_page.close_modal()

        assert main_page.is_modal_closed()

    @allure.title('Счётчик ингредиента увеличивается после добавления')
    def test_ingredient_counter_increases(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()

        before_counter = main_page.get_first_ingredient_counter_value()

        main_page.add_first_ingredient_to_order()

        after_counter = main_page.get_first_ingredient_counter_value()

        assert after_counter > before_counter

    @allure.title('Авторизованный пользователь может оформить заказ')
    def test_authorized_user_can_create_order(self, driver, user):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)

        main_page.open_main_page()
        main_page.click_personal_account_link()

        login_page.login(user['email'], user['password'])

        main_page.wait_for_create_order_button()

        main_page.add_first_ingredient_to_order()
        main_page.click_create_order_button()

        assert main_page.get_order_number_from_modal() != ''
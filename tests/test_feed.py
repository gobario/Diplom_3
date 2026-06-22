import allure

from pages.feed_page import FeedPage
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.profile_page import ProfilePage


@allure.suite('Лента заказов')
class TestFeed:

    @allure.title('Открывается окно с деталями заказа')
    def test_order_modal_opens(self, driver):
        feed_page = FeedPage(driver)

        feed_page.open_feed_page()
        feed_page.click_first_order()

        assert feed_page.is_order_modal_opened()

    @allure.title('Заказ пользователя из истории отображается в ленте заказов')
    def test_user_order_from_history_displayed_in_feed(self, driver, user):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        profile_page = ProfilePage(driver)
        feed_page = FeedPage(driver)

        main_page.open_main_page()
        main_page.click_personal_account_link()
        login_page.login(user['email'], user['password'])
        main_page.wait_for_create_order_button()

        main_page.add_first_ingredient_to_order()
        main_page.click_create_order_button()
        main_page.get_order_number_from_modal()
        main_page.close_modal()

        main_page.click_personal_account_link()
        profile_page.click_order_history_link()
        history_order_number = profile_page.get_first_history_order_number()

        feed_page.open_feed_page()
        feed_page.wait_for_order_number_in_feed(history_order_number)

        assert history_order_number in feed_page.get_order_numbers()

    @allure.title('После создания заказа счётчик Выполнено за всё время увеличивается')
    def test_total_counter_increases_after_order_created(self, driver, user):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        feed_page = FeedPage(driver)

        feed_page.open_feed_page()
        before_counter = feed_page.get_total_counter_value()

        main_page.open_main_page()
        main_page.click_personal_account_link()
        login_page.login(user['email'], user['password'])
        main_page.wait_for_create_order_button()
        main_page.add_first_ingredient_to_order()
        main_page.click_create_order_button()
        main_page.get_order_number_from_modal()

        feed_page.open_feed_page()
        after_counter = feed_page.get_total_counter_value()

        assert after_counter > before_counter

    @allure.title('После создания заказа счётчик Выполнено за сегодня увеличивается')
    def test_today_counter_increases_after_order_created(self, driver, user):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        feed_page = FeedPage(driver)

        feed_page.open_feed_page()
        before_counter = feed_page.get_today_counter_value()

        main_page.open_main_page()
        main_page.click_personal_account_link()
        login_page.login(user['email'], user['password'])
        main_page.wait_for_create_order_button()
        main_page.add_first_ingredient_to_order()
        main_page.click_create_order_button()
        main_page.get_order_number_from_modal()

        feed_page.open_feed_page()
        feed_page.wait_for_today_counter_increases(before_counter)

        assert feed_page.get_today_counter_value() > before_counter

    @allure.title('После оформления заказа номер появляется в ленте заказов')
    def test_order_number_appears_in_feed_after_order_created(self, driver, user):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        profile_page = ProfilePage(driver)
        feed_page = FeedPage(driver)

        main_page.open_main_page()
        main_page.click_personal_account_link()
        login_page.login(user['email'], user['password'])
        main_page.wait_for_create_order_button()

        main_page.add_first_ingredient_to_order()
        main_page.click_create_order_button()
        main_page.get_order_number_from_modal()
        main_page.close_modal()

        main_page.click_personal_account_link()
        profile_page.click_order_history_link()
        order_number = profile_page.get_first_history_order_number()

        feed_page.open_feed_page()
        feed_page.wait_for_order_number_in_feed(order_number)

        assert order_number in feed_page.get_order_numbers()
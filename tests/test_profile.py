import allure

from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.profile_page import ProfilePage
from urls import LOGIN_URL, PROFILE_URL, ORDER_HISTORY_URL


@allure.suite('Личный кабинет')
class TestProfile:

    @allure.title('Переход в личный кабинет по клику на Личный Кабинет')
    def test_go_to_profile_by_personal_account_click(self, driver, user):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)

        main_page.open_main_page()
        main_page.click_personal_account_link()

        login_page.login(user['email'], user['password'])

        main_page.wait_for_create_order_button()
        main_page.click_personal_account_link()
        main_page.wait_for_url_contains('/account/profile')

        assert PROFILE_URL in main_page.get_current_url()

    @allure.title('Переход в раздел История заказов')
    def test_go_to_order_history_from_profile(self, driver, user):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        profile_page = ProfilePage(driver)

        main_page.open_main_page()
        main_page.click_personal_account_link()

        login_page.login(user['email'], user['password'])

        main_page.wait_for_create_order_button()
        main_page.click_personal_account_link()

        profile_page.click_order_history_link()
        profile_page.wait_for_url_contains('/account/order-history')

        assert ORDER_HISTORY_URL in profile_page.get_current_url()

    @allure.title('Выход из аккаунта')
    def test_logout_from_account(self, driver, user):
        main_page = MainPage(driver)
        login_page = LoginPage(driver)
        profile_page = ProfilePage(driver)

        main_page.open_main_page()
        main_page.click_personal_account_link()

        login_page.login(user['email'], user['password'])

        main_page.wait_for_create_order_button()
        main_page.click_personal_account_link()

        profile_page.click_logout_button()
        profile_page.wait_for_url_contains('/login')

        assert LOGIN_URL in profile_page.get_current_url()
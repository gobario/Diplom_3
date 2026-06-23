import allure

from pages.forgot_password_page import ForgotPasswordPage
from pages.login_page import LoginPage
from pages.reset_password_page import ResetPasswordPage
from urls import FORGOT_PASSWORD_URL, RESET_PASSWORD_URL


@allure.suite('Восстановление пароля')
class TestPasswordRecovery:

    @allure.title('Переход на страницу восстановления пароля')
    def test_go_to_forgot_password_page(self, driver):
        login_page = LoginPage(driver)

        login_page.open_login_page()
        login_page.click_restore_password_link()
        login_page.wait_for_url_contains('/forgot-password')

        assert FORGOT_PASSWORD_URL in login_page.get_current_url()

    @allure.title('Ввод почты и клик по кнопке Восстановить')
    def test_set_email_and_click_restore_button(self, driver, user):
        login_page = LoginPage(driver)
        forgot_password_page = ForgotPasswordPage(driver)

        login_page.open_login_page()
        login_page.click_restore_password_link()
        forgot_password_page.set_email(user['email'])
        forgot_password_page.click_restore_button()
        forgot_password_page.wait_for_url_contains('/reset-password')

        assert RESET_PASSWORD_URL in forgot_password_page.get_current_url()

    @allure.title('Кнопка показать/скрыть пароль делает поле активным')
    def test_click_show_password_button_makes_password_field_active(self, driver, user):
        login_page = LoginPage(driver)
        forgot_password_page = ForgotPasswordPage(driver)
        reset_password_page = ResetPasswordPage(driver)

        login_page.open_login_page()
        login_page.click_restore_password_link()
        forgot_password_page.set_email(user['email'])
        forgot_password_page.click_restore_button()
        reset_password_page.click_show_password_button()

        assert reset_password_page.is_password_field_active()
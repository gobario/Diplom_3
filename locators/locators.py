from selenium.webdriver.common.by import By


class HeaderLocators:
    CONSTRUCTOR_LINK = (By.XPATH, ".//p[text()='Конструктор']")
    ORDER_FEED_LINK = (By.XPATH, ".//p[text()='Лента Заказов']")
    PERSONAL_ACCOUNT_LINK = (By.XPATH, ".//p[text()='Личный Кабинет']")


class LoginPageLocators:
    EMAIL_INPUT = (By.XPATH, ".//label[text()='Email']/following-sibling::input")
    PASSWORD_INPUT = (By.XPATH, ".//input[@type='password']")
    LOGIN_BUTTON = (By.XPATH, ".//button[text()='Войти']")
    RESTORE_PASSWORD_LINK = (By.XPATH, ".//a[text()='Восстановить пароль']")


class ForgotPasswordPageLocators:
    EMAIL_INPUT = (By.XPATH, ".//label[text()='Email']/following-sibling::input")
    RESTORE_BUTTON = (By.XPATH, ".//button[text()='Восстановить']")


class ResetPasswordPageLocators:
    PASSWORD_INPUT = (By.XPATH, ".//input[@name='Введите новый пароль']")
    SHOW_PASSWORD_BUTTON = (By.XPATH, ".//div[contains(@class, 'input__icon')]")
    ACTIVE_PASSWORD_FIELD = (By.XPATH, ".//div[contains(@class, 'input_status_active')]")


class ProfilePageLocators:
    ORDER_HISTORY_LINK = (By.XPATH, ".//a[text()='История заказов']")
    LOGOUT_BUTTON = (By.XPATH, ".//button[text()='Выход']")
    FIRST_HISTORY_ORDER = (By.XPATH, "(.//a[contains(@class, 'OrderHistory_link')])[1]")

class MainPageLocators:
    LOGIN_TO_ACCOUNT_BUTTON = (By.XPATH, ".//button[text()='Войти в аккаунт']")
    CREATE_ORDER_BUTTON = (By.XPATH, ".//button[text()='Оформить заказ']")
    FIRST_INGREDIENT = (By.XPATH, "(.//a[contains(@class, 'BurgerIngredient_ingredient')])[1]")
    FIRST_INGREDIENT_COUNTER = (By.XPATH, "(.//p[contains(@class, 'counter_counter__num')])[1]")
    MODAL = (By.XPATH, ".//section[contains(@class, 'Modal_modal_opened')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, ".//button[contains(@class, 'Modal_modal__close')]")
    CONSTRUCTOR_BASKET = (By.XPATH, ".//section[contains(@class, 'BurgerConstructor_basket')]")
    ORDER_NUMBER_MODAL = (By.XPATH, ".//h2[contains(@class, 'Modal_modal__title_shadow')]")

class FeedPageLocators:
    FIRST_ORDER = (By.XPATH, "(.//a[contains(@href, '/feed/')])[1]")
    ORDER_MODAL = (By.XPATH, ".//section[contains(@class, 'Modal_modal_opened')]")
    TOTAL_COUNTER = (By.XPATH, "(.//p[contains(@class, 'OrderFeed_number')])[1]")
    TODAY_COUNTER = (By.XPATH, "(.//p[contains(@class, 'OrderFeed_number')])[2]")
    IN_PROGRESS_ORDER_NUMBERS = (By.XPATH, ".//ul[contains(@class, 'OrderFeed_orderListReady')]/li")
    ORDER_CARDS = (By.XPATH, ".//a[contains(@href, '/feed/')]")
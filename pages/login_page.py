"""
Login Page Object

Bu klass saucedemo.com login sahifasidagi barcha elementlar
va harakatlarni (action) o'zida jamlaydi. Test kodida biz
to'g'ridan-to'g'ri "css selector" yozmaymiz - buning o'rniga
shu klassning metodlarini chaqiramiz.

Nima uchun shunday qilamiz?
- Agar saytda element ID o'zgarsa, faqat SHU faylni tuzatamiz,
  testlarning o'ziga tegmaymiz.
- Test kodini o'qish osonroq bo'ladi: login_page.login("user", "pass")
  css/xpath'larga qaraganda ancha tushunarli.
"""

from playwright.sync_api import Page


class LoginPage:
    URL = "https://www.saucedemo.com/"

    def __init__(self, page: Page):
        self.page = page
        # Locatorlar - saytdagi elementlarning "manzili"
        self.username_input = page.locator("#user-name")
        self.password_input = page.locator("#password")
        self.login_button = page.locator("#login-button")
        self.error_message = page.locator("[data-test='error']")

    def open(self):
        """Login sahifasiga o'tish"""
        self.page.goto(self.URL)

    def login(self, username: str, password: str):
        """Login formasini to'ldirib, tizimga kirish"""
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def get_error_text(self) -> str:
        """Xato xabari matnini olish (noto'g'ri login uchun)"""
        return self.error_message.text_content()

    def is_error_visible(self) -> bool:
        """Xato xabari ko'rinyaptimi yoki yo'qmi"""
        return self.error_message.is_visible()

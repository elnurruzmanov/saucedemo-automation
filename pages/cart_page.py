"""
Cart Page Object

Savat sahifasidagi mahsulotlarni tekshirish va
checkout jarayonini boshlash uchun.
"""

from playwright.sync_api import Page


class CartPage:
    URL = "https://www.saucedemo.com/cart.html"

    def __init__(self, page: Page):
        self.page = page
        self.cart_items = page.locator(".cart_item")
        self.checkout_button = page.locator("#checkout")

    def get_item_count(self) -> int:
        """Savatdagi mahsulotlar sonini sanash"""
        return self.cart_items.count()

    def get_item_names(self) -> list:
        """Savatdagi mahsulot nomlarini olish"""
        return self.page.locator(".inventory_item_name").all_text_contents()

    def start_checkout(self):
        """Checkout jarayonini boshlash"""
        self.checkout_button.click()

"""
Products Page Object

Login muvaffaqiyatli bo'lgandan keyin foydalanuvchi shu sahifaga
tushadi. Bu yerda mahsulotlar ro'yxati, savatga qo'shish tugmalari
va savat ikonkasi joylashgan.
"""

from playwright.sync_api import Page


class ProductsPage:
    URL = "https://www.saucedemo.com/inventory.html"

    def __init__(self, page: Page):
        self.page = page
        self.page_title = page.locator(".title")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_icon = page.locator(".shopping_cart_link")
        self.inventory_items = page.locator(".inventory_item")

    def is_loaded(self) -> bool:
        """Sahifa to'g'ri ochilganini tekshirish"""
        return self.page.url == self.URL and self.page_title.is_visible()

    def add_product_to_cart(self, product_name: str):
        """
        Mahsulot nomi bo'yicha 'Add to cart' tugmasini bosish.
        Masalan: add_product_to_cart('Sauce Labs Backpack')
        """
        # Saucedemo'da tugma ID'si mahsulot nomiga bog'liq bo'lgani uchun
        # nom bo'yicha qidiramiz - bu yondashuv real loyihalarda ham
        # ko'p uchraydi (data-driven locator)
        item = self.page.locator(".inventory_item", has_text=product_name)
        item.locator("button", has_text="Add to cart").click()

    def get_cart_count(self) -> int:
        """Savatdagi mahsulotlar sonini olish"""
        if self.cart_badge.is_visible():
            return int(self.cart_badge.text_content())
        return 0

    def go_to_cart(self):
        """Savat sahifasiga o'tish"""
        self.cart_icon.click()

    def get_all_product_names(self) -> list:
        """Sahifadagi barcha mahsulot nomlarini olish"""
        return self.page.locator(".inventory_item_name").all_text_contents()

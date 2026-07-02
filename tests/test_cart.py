"""
Cart (Savat) Test'lari

Bu testlar ketma-ket harakatlarni tekshiradi: login -> mahsulot
qo'shish -> savatni tekshirish. Bu "end-to-end" (E2E) test
deb ataladi - foydalanuvchi yo'lini boshidan oxirigacha kuzatadi.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from test_data import VALID_USER, PRODUCT_NAME


def login_as_valid_user(page):
    """
    Yordamchi funksiya (helper): har bir cart testida login
    qayta-qayta yozilmasligi uchun.
    """
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(VALID_USER["username"], VALID_USER["password"])
    return ProductsPage(page)


def test_add_single_product_to_cart(page):
    """Bitta mahsulotni savatga qo'shish va badge sonini tekshirish"""
    products_page = login_as_valid_user(page)

    products_page.add_product_to_cart(PRODUCT_NAME)

    assert products_page.get_cart_count() == 1, "Savat badge'ida 1 ta mahsulot ko'rsatilishi kerak"


def test_cart_shows_correct_product(page):
    """Savatga qo'shilgan mahsulot to'g'ri sahifada ko'rinishini tekshirish"""
    products_page = login_as_valid_user(page)
    products_page.add_product_to_cart(PRODUCT_NAME)
    products_page.go_to_cart()

    cart_page = CartPage(page)
    item_names = cart_page.get_item_names()

    assert PRODUCT_NAME in item_names, f"'{PRODUCT_NAME}' savatda ko'rinishi kerak"
    assert cart_page.get_item_count() == 1


def test_cart_badge_not_visible_when_empty(page):
    """Savat bo'sh bo'lganda badge ko'rinmasligi kerak"""
    products_page = login_as_valid_user(page)

    assert products_page.get_cart_count() == 0, "Bo'sh savatda badge son ko'rsatmasligi kerak"

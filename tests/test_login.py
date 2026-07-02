"""
Login Test'lari

Diqqat qiling: bu yerda hech qanday CSS selector yoki xpath yo'q.
Faqat "nima qilish kerak" yozilgan - "qanday qilish kerak" esa
pages/login_page.py faylida.

Bu POM arxitekturasining asosiy g'oyasi.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from test_data import VALID_USER, LOCKED_USER, INVALID_USER


def test_successful_login(page):
    """
    Positive test: to'g'ri login/parol bilan kirish muvaffaqiyatli bo'lishi kerak.
    Natija: foydalanuvchi Products sahifasiga tushadi.
    """
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(VALID_USER["username"], VALID_USER["password"])

    products_page = ProductsPage(page)
    assert products_page.is_loaded(), "Login muvaffaqiyatli bo'lgandan keyin Products sahifasi ochilishi kerak"


def test_login_with_invalid_credentials(page):
    """
    Negative test: noto'g'ri login/parol bilan kirishga urinish.
    Natija: xato xabari chiqishi kerak, foydalanuvchi ichkariga kirmasligi kerak.
    """
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(INVALID_USER["username"], INVALID_USER["password"])

    assert login_page.is_error_visible(), "Noto'g'ri ma'lumot bilan xato xabari chiqishi kerak"
    assert "do not match" in login_page.get_error_text().lower()


def test_locked_out_user_cannot_login(page):
    """
    Edge case: bloklangan foydalanuvchi kirmasligi kerak.
    Bu real bank tizimlarida ham muhim stsenariy -
    bloklangan hisob bilan kirishga urinish.
    """
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(LOCKED_USER["username"], LOCKED_USER["password"])

    assert login_page.is_error_visible()
    assert "locked out" in login_page.get_error_text().lower()


def test_empty_credentials_shows_error(page):
    """
    Edge case: bo'sh maydonlar bilan submit qilish.
    """
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("", "")

    assert login_page.is_error_visible(), "Bo'sh maydonlar uchun xato xabari chiqishi kerak"

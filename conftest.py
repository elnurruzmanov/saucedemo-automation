"""
conftest.py - Pytest avtomatik shu faylni topib, ishlatadi.

Bu yerda "fixture" deb ataladigan narsa bor - bu har bir test
oldidan avtomatik ishga tushadigan tayyorgarlik kodi.

Masalan: har bir test uchun yangi brauzer sahifasi ochish,
va test tugagach uni yopish - buni har safar qo'lda yozish
o'rniga shu yerda BIR MARTA yozamiz, testlar shunchaki
"page" parametrini so'rab oladi.
"""

import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="function")
def page():
    """
    Har bir test uchun toza (yangi) brauzer sahifasi beradi.
    Test tugagandan keyin brauzerni avtomatik yopadi.

    headless=True -> brauzer oynasi ko'rinmaydi (server/CI uchun tez)
    headless=False -> brauzer oynasi ochiladi, harakatlarni ko'rasiz
    (o'rganish paytida False qilib qo'ying, ko'rib turing!)
    """
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
browser = playwright.chromium.launch(headless=False, slow_mo=1000)
        context = browser.new_context()
        test_page = context.new_page()

        yield test_page  # <-- shu yerda test ishga tushadi

        # Test tugagandan keyin shu qism ishlaydi (cleanup)
        context.close()
        browser.close()

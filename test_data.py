"""
Test Data

Login ma'lumotlari kod ichida "hardcode" qilinmasdan, shu yerda
saqlanadi. Real loyihalarda bu ma'lumotlar .env fayl yoki
maxsus config'dan olinadi (parol kabi maxfiy narsalar hech qachon
Git'ga ochiq yuklanmaydi!).

saucedemo.com o'zi ochiq test uchun mo'ljallangan foydalanuvchilarni beradi:
"""

VALID_USER = {
    "username": "standard_user",
    "password": "secret_sauce"
}

LOCKED_USER = {
    "username": "locked_out_user",
    "password": "secret_sauce"
}

INVALID_USER = {
    "username": "wrong_user",
    "password": "wrong_password"
}

PRODUCT_NAME = "Sauce Labs Backpack"

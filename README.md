# SauceDemo Automation Framework

Python + Playwright + Pytest asosida qurilgan Web UI Automation loyihasi.
Page Object Model (POM) arxitekturasidan foydalanadi.

## Loyiha strukturasi

```
saucedemo-automation/
├── pages/                  # Page Object klasslari
│   ├── login_page.py
│   ├── products_page.py
│   └── cart_page.py
├── tests/                  # Test fayllari
│   ├── test_login.py
│   └── test_cart.py
├── conftest.py             # Pytest fixture (brauzer sozlamalari)
├── test_data.py            # Test uchun login ma'lumotlari
└── requirements.txt        # Kerakli kutubxonalar
```

## O'rnatish (birinchi marta)

1. Python 3.10+ o'rnatilganligiga ishonch hosil qiling:
   ```bash
   python3 --version
   ```

2. Virtual environment yarating va faollashtiring:
   ```bash
   python3 -m venv venv

   # Mac/Linux uchun:
   source venv/bin/activate

   # Windows uchun:
   venv\Scripts\activate
   ```

3. Kutubxonalarni o'rnating:
   ```bash
   pip install -r requirements.txt
   ```

4. Playwright brauzerlarini o'rnating (BIR MARTA kerak):
   ```bash
   playwright install
   ```

## Testlarni ishga tushirish

Barcha testlarni ishga tushirish:
```bash
pytest
```

Faqat login testlarini ishga tushirish:
```bash
pytest tests/test_login.py
```

Batafsil (verbose) natija bilan:
```bash
pytest -v
```

HTML hisobot (report) bilan:
```bash
pytest --html=report.html --self-contained-html
```
Bu buyruqdan keyin `report.html` faylini brauzerda oching - chiroyli
vizual hisobot ko'rasiz (qaysi test o'tdi, qaysi tushib qoldi).

## Brauzerni "ko'rib" test qilish

Standart holatda brauzer fonda (headless) ishlaydi - ekranda ko'rinmaydi.
Agar brauzer harakatlarini jonli ko'rmoqchi bo'lsangiz, `conftest.py`
faylida quyidagini o'zgartiring:

```python
browser = playwright.chromium.launch(headless=True)   # <- shu qatorni
browser = playwright.chromium.launch(headless=False)  # <- shunga o'zgartiring
```

O'rganish paytida `headless=False` qilib qo'yish tavsiya etiladi -
shunda Playwright qanday klik qilayotganini, yozayotganini o'z
ko'zingiz bilan kuzatasiz.

## Keyingi qadamlar (o'zingiz qo'shishingiz mumkin)

- [ ] Checkout jarayoni uchun yangi Page Object va testlar (`checkout_page.py`)
- [ ] Sort/filter funksionalligini tekshiruvchi testlar
- [ ] Turli foydalanuvchilar (`problem_user`, `performance_glitch_user`) uchun testlar
- [ ] GitHub Actions bilan CI/CD sozlash (testlar har push'da avtomatik ishga tushishi)
- [ ] Allure report integratsiyasi

## Nima uchun shunday yozilgan (arxitektura tushuntirishi)

- **Page Object Model**: har bir sahifa alohida klass. Agar sayt dizayni
  o'zgarsa, faqat `pages/` papkasidagi tegishli faylni tuzatasiz -
  testlarning o'ziga tegmaysiz.
- **conftest.py**: brauzerni ochish/yopish har bir testda qo'lda
  takrorlanmasligi uchun "fixture" orqali avtomatlashtirilgan.
- **test_data.py**: login ma'lumotlari kod ichida "hardcode"
  qilinmagan - bu real loyihalarda parollarni xavfsiz saqlash
  amaliyotining boshlang'ich shakli.

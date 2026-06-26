# 🚀 SauceDemo UI Automation Framework

A Python-based UI Automation Framework developed using **Playwright**, **Pytest**, and the **Page Object Model (POM)** design pattern to automate and validate key user workflows on the SauceDemo e-commerce application.

The project demonstrates modern UI automation practices including reusable page objects, fixtures, assertions, and clean test organization.

---

## 📌 Project Overview

This framework automates common end-to-end user scenarios such as authentication, product management, cart operations, checkout, and logout.

The project is designed to demonstrate industry-standard automation practices using Python and Playwright.

---

## 🛠️ Tech Stack

- Python
- Playwright
- Pytest
- Pytest-Playwright
- Page Object Model (POM)

---

## 📂 Project Structure

```text
SauceDemo_UI_Automation
│
├── pages
│   ├── saucedemo_login_page.py
│   ├── saucedemo_inventory_page.py
│   └── saucedemo_cart_page.py
│
├── tests
│   ├── test_login_saucedemo.py
│   ├── test_invalid_login_saucedemo.py
│   ├── test_add_product.py
│   ├── test_remove_product.py
│   ├── test_checkout_product.py
│   └── test_logout.py
│
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

---

## ✅ Test Scenarios Covered

### Login

- Verify successful login with valid credentials
- Verify user is redirected to the Products page

### Invalid Login

- Verify login fails with invalid credentials
- Validate appropriate error message is displayed

### Product Management

- Sort products (Z to A)
- Add first product to cart
- Verify shopping cart badge
- Open shopping cart

### Remove Product

- Remove product from cart
- Verify cart is empty
- Verify cart badge is removed

### Checkout

- Add product to cart
- Complete checkout process
- Verify successful order completion

### Logout

- Logout from application
- Verify user is redirected to Login page

---

## 🧩 Framework Features

- Page Object Model (POM)
- Pytest Fixtures
- Reusable Page Classes
- Explicit Assertions using Playwright Expect
- Clean Test Separation
- Browser Configuration using pytest.ini

---

## ▶️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/saucedemo-ui-automation.git
```

Navigate to the project

```bash
cd saucedemo-ui-automation
```

Install dependencies

```bash
pip install -r requirements.txt
```

Install Playwright browsers

```bash
playwright install
```

---

## ▶️ Running Tests

Run complete test suite

```bash
pytest
```

Run tests with verbose output

```bash
pytest -v
```

Run a specific test

```bash
pytest tests/test_login_saucedemo.py
```

Generate HTML report

```bash
pytest --html=reports/report.html --self-contained-html
```

---

## 📊 Sample Test Execution

```text
============================= test session starts =============================

collected 6 items

tests/test_login_saucedemo.py               PASSED
tests/test_invalid_login_saucedemo.py       PASSED
tests/test_add_product.py                   PASSED
tests/test_remove_product.py                PASSED
tests/test_checkout_product.py              PASSED
tests/test_logout.py                        PASSED

============================== 6 passed ==============================
```

---

## 🎯 Key Learning Outcomes

This project demonstrates:

- UI Automation using Playwright
- Page Object Model (POM)
- Pytest Framework
- Test Fixtures
- Browser Automation
- Web Element Locators
- Assertions using Playwright Expect API
- End-to-End Functional Testing
- Test Reusability and Maintainability

---

## 🔮 Future Enhancements

- Data-driven Testing
- Cross-browser Execution
- Parallel Test Execution
- Screenshot Capture on Failure
- Logging
- Allure Reporting
- GitHub Actions CI/CD Integration

---

## 👩‍💻 Author

**Surabhi Chugh**

QA Engineer transitioning from Manual Testing to Automation Testing using Python, Postman, Pytest, Requests, and Playwright.

---

## 📌 Application Under Test

Website:
https://www.saucedemo.com/
# 🎭 Playwright Automation Testing Framework

A professional end-to-end test automation framework built with **Playwright + Python** using the **Page Object Model (POM)** design pattern.

---

## 🛠 Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.x | Programming Language |
| Playwright | Browser Automation |
| Pytest | Test Framework |
| Page Object Model | Design Pattern |

---

## 📁 Project Structure

```
playwright-automation-tests/
│
├── pages/                  # Page Object Model classes
│   ├── login_page.py       # Login page actions & locators
│   ├── search_page.py      # Search page actions & locators
│   └── cart_page.py        # Cart page actions & locators
│
├── tests/                  # Test files
│   ├── test_login.py       # Login / Logout test cases
│   ├── test_search.py      # Product search test cases
│   └── test_cart.py        # Add to cart test cases
│
├── conftest.py             # Pytest fixtures (browser/page setup)
├── requirements.txt        # Project dependencies
└── README.md
```

---

## ✅ Test Cases Covered

### 🔐 Login Module
- Valid user login
- Invalid credentials login
- User logout

### 🔍 Search Module
- Search existing product
- Search invalid/non-existent product
- Empty search query

### 🛒 Cart Module
- Add product to cart
- Verify cart page loads correctly

---

## ▶️ How to Run

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/playwright-automation-tests.git
cd playwright-automation-tests
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
playwright install
```

### 3. Run all tests
```bash
pytest tests/
```

### 4. Run specific test file
```bash
pytest tests/test_login.py -v
```

### 5. Run with HTML report
```bash
pytest tests/ --html=report.html
```

---

## 🌐 Application Under Test

**Website:** [Automation Exercise](https://automationexercise.com)
A free e-commerce practice website for automation testing.

---

## 👩‍💻 Author

**Hemalatha Murugesan**
QA Engineer | Playwright | Python | API Testing | Postman

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue)](https://www.linkedin.com/in/hemalatha-murugesan-0392021a4)

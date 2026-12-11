# Cross-Browser Test Automation Suite

A Python-based web automation testing project built using **Playwright and Pytest** to automate and validate essential e-commerce workflows on [SauceDemo](https://www.saucedemo.com/).

The project focuses on testing user interactions, validating application functionality, and identifying issues across important e-commerce workflows.

## Project Overview

This project automates key e-commerce functionalities, including user authentication, product visibility, shopping cart operations, and checkout.

The objective is to build a reliable automated testing suite that reduces manual testing effort and improves application quality.

## Tech Stack

- **Programming Language:** Python
- **Automation Framework:** Playwright
- **Testing Framework:** Pytest
- **Browser:** Chrome / Chromium
- **Version Control:** Git and GitHub
- **IDE:** Visual Studio Code

## Automated Test Cases

The project currently contains five automated test cases:

| Test Case | Description | Status |
|---|---|---|
| Successful Login | Verifies that valid credentials allow users to log in. | Passed |
| Products Display | Checks whether products are displayed correctly. | Passed |
| Add to Cart | Verifies that a product can be added to the shopping cart. | Passed |
| Remove from Cart | Checks whether a product can be removed from the cart. | Passed |
| Checkout | Validates the checkout workflow and order overview. | Passed |

**Test Execution Result: 5/5 Passed**

## Project Structure

```text
crossbrowser-test-suite-project/
│
├── test_browser.py
├── test_demo.py
├── test_ecommerce.py
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Dishti26/crossbrowser-test-suite-project.git
```

### 2. Navigate to the project directory

```bash
cd crossbrowser-test-suite-project
```

### 3. Create a virtual environment

```bash
python3 -m venv .venv
```

### 4. Activate the environment

For macOS:

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
pip install pytest playwright
```

### 6. Install the browser

```bash
playwright install chromium
```

## Running the Tests

Run all automated tests:

```bash
python -m pytest -v
```

Run the e-commerce test suite:

```bash
python -m pytest test_ecommerce.py -v
```

## Key Learnings

Through this project, I gained practical experience in:

- Automating web application workflows using Playwright.
- Writing and executing test cases using Pytest.
- Handling browser interactions and page elements.
- Validating login, product, cart, and checkout functionalities.
- Debugging automation failures and improving test reliability.
- Managing project versions using Git and GitHub.

## Future Enhancements

- Integrate BrowserStack for cross-browser and real-device testing.
- Implement GitHub Actions for Continuous Integration (CI).
- Generate automated test execution reports.
- Expand test coverage with additional e-commerce scenarios.

## Project Repository

[GitHub – Cross-Browser Test Automation Suite](https://github.com/Dishti26/crossbrowser-test-suite-project)

---

**Author:** Dishti

*Building practical automation testing projects and exploring software quality engineering.*

# High Level Project flow -
Tests → Pages → Utils → Fixtures → Config/Test Data → Browser → Reports.


# Detailed Project Execution Flow
- Framework built using Playwright + pytest with Python following the Page Object Model (POM) design.
- Test execution starts using the command pytest, which reads configuration from pytest.ini.
- Global setup and shared fixtures are managed through conftest.py.
- Browser setup is handled in fixtures/browser_fixture.py, which launches the Playwright browser and provides a page object to tests.
- All test scenarios are stored in the tests/ folder (e.g., test_home_page.py, test_demo_signup_page.py).
- Tests interact with Page Object classes in the pages/ folder, which contain locators and reusable page actions.
- Common reusable functions and base methods are maintained in the utils/ folder (base_page.py, helper.py).
- Environment settings such as base URLs and browser configuration are stored in config/config.py.
- Test inputs are maintained separately in test_data/ (e.g., test_data.json) to support data-driven testing.
- Page methods interact with the browser through Playwright to perform actions like navigation, clicks, and UI validation.
- After execution, logs, screenshots, and results are saved in the reports/ folder.
- Allure Report can generate visual dashboards for test results.



# Project Folder Structure

ig_international_pom_framework
│
├── pages/                     # Page Object Models
│   ├── __init__.py
│   ├── home_page.py
│   └── demo_signup_page.py
│
├── tests/                     # Test cases
│   ├── __init__.py
│   ├── test_home_page.py
│   └── test_demo_signup_page.py
│
├── utils/                     # Reusable helpers
│   ├── __init__.py
│   ├── base_page.py
│   └── helper.py
│
├── fixtures/                  # Custom pytest fixtures
│   ├── __init__.py
│   └── browser_fixture.py
│
├── test_data/                 # Test data storage
│   ├── __init__.py
│   └── test_data.json
│
├── config/                    # Environment configs
│   ├── __init__.py
│   └── config.py
│
├── reports/                   # Test reports & screenshots
│
├── conftest.py                # Global pytest fixtures
│
├── pytest.ini                 # Pytest configuration
│
└── requirements.txt           # Project dependencies


# High Level Automation Flow

                ┌──────────────────────┐
                │      pytest run      │
                │   (pytest command)   │
                └──────────┬───────────┘
                           │
                           ▼
                ┌──────────────────────┐
                │      pytest.ini      │
                │  Test configuration  │
                └──────────┬───────────┘
                           │
                           ▼
                ┌──────────────────────┐
                │      conftest.py     │
                │ Global pytest setup  │
                └──────────┬───────────┘
                           │
                           ▼
                ┌──────────────────────┐
                │  fixtures/browser    │
                │  Launch browser      │
                │  Create page object  │
                └──────────┬───────────┘
                           │
                           ▼
                ┌──────────────────────┐
                │        tests/        │
                │ Test cases executed  │
                └──────────┬───────────┘
                           │
                           ▼
                ┌──────────────────────┐
                │        pages/        │
                │ Page Object Models   │
                │ (locators + actions) │
                └──────────┬───────────┘
                           │
                           ▼
                ┌──────────────────────┐
                │        utils/        │
                │ reusable functions   │
                │ BasePage / helpers   │
                └──────────┬───────────┘
                           │
                           ▼
                ┌──────────────────────┐
                │     config/          │
                │ environment configs  │
                └──────────┬───────────┘
                           │
                           ▼
                ┌──────────────────────┐
                │    test_data/        │
                │ JSON / test inputs   │
                └──────────┬───────────┘
                           │
                           ▼
                ┌──────────────────────┐
                │     Playwright       │
                │ Browser automation   │
                └──────────┬───────────┘
                           │
                           ▼
                ┌──────────────────────┐
                │       reports/       │
                │ logs / screenshots   │
                │ test execution data  │
                └──────────────────────┘
# Purpose
# Creates browser session for tests.
# Steps:
# 1️Launch browser
# 2️Create context
# 3️Open page
# 4️Provide page to test
# 5️Close browser after test


import pytest
from playwright.sync_api import sync_playwright
from config.config import HEADLESS


@pytest.fixture(scope="function")
def page():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=HEADLESS)
        context = browser.new_context()
        page = context.new_page()

        yield page

        context.close()
        browser.close()
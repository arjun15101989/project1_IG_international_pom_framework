# Purpose
# Contains:
# Home page locators
# Home page actions

# Example actions:
# open home page
# verify demo CTA
# click demo CTA

from playwright.sync_api import expect
from utils.base_page import BasePage
from config.config import BASE_URL


class HomePage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        self.demo_cta = page.get_by_role("link", name="Create demo account").first

    def open_home_page(self):
        self.navigate(BASE_URL)

    def verify_demo_cta_visible(self):
        expect(self.demo_cta).to_be_visible()

    def click_demo_account(self):

        with self.page.context.expect_page() as new_tab:
            self.demo_cta.click()

        return new_tab.value
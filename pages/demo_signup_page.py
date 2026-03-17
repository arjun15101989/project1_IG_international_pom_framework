from playwright.sync_api import expect
from utils.base_page import BasePage
from config.config import DEMO_URL


class DemoSignupPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        self.first_name = page.locator("input[name=\"forename\"]")
        self.last_name = page.locator("input[name=\"surname\"]")
        self.username = page.locator("input[name=\"username\"]")
        self.password = page.locator("input[name=\"password\"]")
        self.contact_number = page.locator("input[name=\"mainContactNumber\"]")
        self.email = page.locator("input[name=\"email\"]")
        self.country = page.get_by_text("Country of residence", exact=True)
        self.radio_yes = page.get_by_label("Yes")
        self.radio_no = page.get_by_label("No")
        self.try_demo_cta = page.get_by_role("button", name="Try our demo")
        self.privacy_link = page.get_by_role("link", name="privacy notice and access policy")

    def open_demo_page(self):
        self.navigate(DEMO_URL)
        self.wait_for_page_load()

    def verify_signup_fields(self):

        expect(self.first_name).to_be_visible()
        expect(self.last_name).to_be_visible()
        expect(self.username).to_be_visible()
        expect(self.password).to_be_visible()
        expect(self.contact_number).to_be_visible()
        expect(self.email).to_be_visible()

        expect(self.country).to_be_visible()

        expect(self.radio_yes).to_be_visible()
        expect(self.radio_no).to_be_visible()

        expect(self.try_demo_cta).to_be_visible()
        expect(self.privacy_link).to_be_visible()
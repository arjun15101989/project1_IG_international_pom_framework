#Purpose
# Common functions used by all pages
# Example: navigation,  wait methods,  screenshots, common assertions
# Avoids code duplication.


from playwright.sync_api import Page

class BasePage:

    def __init__(self, page: Page):
        self.page = page

    def navigate(self, url):
        self.page.goto(url)

    def wait_for_page_load(self):
        self.page.wait_for_load_state("load")
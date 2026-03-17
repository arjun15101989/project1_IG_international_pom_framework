from pages.demo_signup_page import DemoSignupPage


def test_signup_page_fields_visible(page):

    demo = DemoSignupPage(page)

    demo.open_demo_page()

    demo.verify_signup_fields()
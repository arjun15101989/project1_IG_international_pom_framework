

from pages.home_page import HomePage


def test_demo_account_cta_visible(page):

    home = HomePage(page)

    home.open_home_page()

    home.verify_demo_cta_visible()

    print("✅ Demo CTA VISIBLE!")


def test_demo_account_cta_clickable(page):

    home = HomePage(page)

    home.open_home_page()

    new_page = home.click_demo_account()

    assert new_page.url == "https://www.ig.com/en/demo-account"

    print("Demo Account Sign up page loaded successfully!")
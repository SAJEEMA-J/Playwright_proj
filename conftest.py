import pytest
from playwright.sync_api import Page
from pages.login_page import LoginPage
from pages.search_page import SearchPage

@pytest.fixture
def logged_in_page(page: Page):
    # 1. Initialize the Page Objects
    login_p = LoginPage(page)
    search_p = SearchPage(page)

    # 2. Perform Login
    print("Navigating to login page...")
    login_p.navigate()
    login_p.login("sajeema2004@gmail.com", "Sajeema#2153045")

    # 3. Wait for the URL to change to '/search'
    try:
        page.wait_for_url("**/search", timeout=60000)
    except Exception as e:
        # This helps you debug if the app crashes or stays on login
        raise Exception(f"Login failed or timed out. Current URL is: {page.url}") from e

    # 4. Handle Cookies (if they appear)
    search_p.handle_cookies()

    # 5. Give the logged-in page to the test
    yield page
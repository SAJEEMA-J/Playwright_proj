from playwright.sync_api import Page

class SearchPage:
    def __init__(self, page: Page):
        self.page = page
        self.search_input = page.get_by_role("textbox").first
        self.college_tab = page.get_by_text("College")
        # Navigation tab used to reset the view
        self.search_nav_tab = page.get_by_role("tab", name="Search")
        self.accept_cookies = page.get_by_role("button", name="Accept all")

    def search_for(self, text: str):
        self.search_input.fill(text)
        self.page.keyboard.press("Enter")
        self.page.get_by_text(text).first.click()

    def click_search_tab(self):
        """Resets view by clicking the main Search tab"""
        self.search_nav_tab.click()

    def handle_cookies(self):
        if self.accept_cookies.is_visible():
            self.accept_cookies.click()
from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        # Locators
        self.login_nav_btn = page.get_by_role("button", name="Login") 
        self.email_input = page.get_by_role("textbox", name="Email address")
        self.password_input = page.get_by_role("textbox", name="Password")
        self.continue_btn = page.get_by_role("button", name="Continue", exact=True)

    def navigate(self):
        """Navigates to the base URL."""
        self.page.goto("https://futurx.app/")

    def login(self, email, password):
        """Performs the login action."""
        # 1. ALWAYS click the login button to open the modal
        # We wait for it to be visible first to avoid race conditions
        self.login_nav_btn.wait_for(state="visible")
        self.login_nav_btn.click()
            
        # 2. Fill credentials
        # Playwright will now wait for the email box to appear
        self.email_input.fill(email)
        self.email_input.press("Enter") 
        self.password_input.fill(password)
        self.continue_btn.click()
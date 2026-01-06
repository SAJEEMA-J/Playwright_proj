from playwright.sync_api import Page

class ProfilePage:
    def __init__(self, page: Page):
        self.page = page
        self.profile_icon = page.get_by_role("img", name="User Avatar")
        self.my_profile_option = page.get_by_text("My Profile")
        
        self.edit_button = page.get_by_role("button", name="edit Edit")
        
        # Inputs
        self.name_input = page.get_by_role("textbox").nth(2)
        # We use a specific class pattern to avoid the top-nav bar
        self.country_dropdown = page.locator(".ant-select-outlined .ant-select-selector").first
        self.zip_input = page.get_by_role("textbox").nth(5)
        self.year_dropdown = page.locator("div:nth-child(5) > .ant-select-selector")
        
        self.save_button = page.get_by_role("button", name="Save")

    def navigate_to_my_profile(self):
        # REMOVED "networkidle" to prevent crashing
        self.page.wait_for_load_state("domcontentloaded")
        
        # Wait for the icon explicitly
        self.profile_icon.wait_for(state="visible", timeout=15000)
        self.profile_icon.click()
        
        self.my_profile_option.wait_for(state="visible")
        self.my_profile_option.click()

    def edit_profile_info(self, name, country, zip_code, year):
        # 1. Enter Edit Mode
        self.edit_button.click()
        
        # 2. Update Name
        self.name_input.click()
        self.name_input.fill(name)
        
        # 3. Update Country (Arrow Down Loop Logic)
        self.country_dropdown.click()
        
        # Keep pressing down until the specific 'country' text is visible
        while not self.page.get_by_text(country, exact=True).is_visible():
            self.page.keyboard.press("ArrowDown")
            
        # Once visible, click it
        self.page.get_by_text(country, exact=True).click()
        
        # 4. Update Zip Code
        self.zip_input.click()
        self.zip_input.fill(zip_code)
        
        # 5. Update Year (Click -> Type -> Enter)
        self.year_dropdown.click()
        self.page.keyboard.type(year)
        self.page.wait_for_timeout(500)
        self.page.keyboard.press("Enter")
        
        # 6. Save
        self.save_button.click()
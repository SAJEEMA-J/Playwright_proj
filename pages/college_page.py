from playwright.sync_api import Page

class CollegePage:
    def __init__(self, page: Page):
        self.page = page
        self.view_all_link = page.get_by_text("View All Colleges")
        
        # Fee Filter Section
        self.fee_slider = page.locator(".ant-slider-track").first
        self.fee_apply_btn = page.get_by_role("button", name="Apply").first
        
        # City Filter Section
        self.city_filter_tab = page.get_by_text("City")

        self.city_slider = page.locator("div:nth-child(4) > .filterContainer > .filterGroup > .sliderWrapper > .ant-slider")
        self.city_apply_btn = page.get_by_role("button", name="Apply").nth(2)
        
        # State Checkbox
        self.alabama_checkbox = page.get_by_role("checkbox", name="Alabama")

    def navigate_to_colleges(self):
        self.view_all_link.click()

    def apply_fee_filter(self):
        self.fee_slider.click()
        self.fee_apply_btn.click()

    def apply_city_filter(self):
        self.city_filter_tab.click()

        self.city_slider.click()
        self.city_apply_btn.click()

    def select_state_alabama(self):
        self.alabama_checkbox.check()
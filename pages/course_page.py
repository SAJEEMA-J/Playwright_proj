from playwright.sync_api import Page

class CoursePage:
    def __init__(self, page: Page):
        self.page = page
        # Using title
        self.course_tab = page.get_by_title("Course")
        self.view_all_courses = page.get_by_text("View All Courses")
        
        # Course Filters
        self.fee_slider = page.locator(".ant-slider").first
        self.fee_apply_btn = page.get_by_role("button", name="Apply").first
        
        # Duration/Other Filter 
        self.second_slider = page.locator("div:nth-child(4) > .filterContainer > .filterGroup > .sliderWrapper > .ant-slider")
        self.second_apply_btn = page.get_by_role("button", name="Apply").nth(2)
        
        # City/Location Filter
        self.city_filter_tab = page.get_by_text("City")
        self.arizona_checkbox = page.get_by_role("checkbox", name="Arizona")

    def navigate_to_courses(self):
        self.course_tab.click()
        self.view_all_courses.click()

    def apply_fee_filter(self):
        self.fee_slider.click()
        self.fee_apply_btn.click()

    def apply_duration_filter(self):
        self.second_slider.click()
        self.second_apply_btn.click()

    def filter_by_location(self):
        self.city_filter_tab.click()
        self.arizona_checkbox.check()
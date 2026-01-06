from playwright.sync_api import expect
from pages.college_page import CollegePage
from pages.course_page import CoursePage
from pages.profile_page import ProfilePage
from pages.search_page import SearchPage

# --- TEST 1: College Filters ---
def test_college_filters(logged_in_page):
    # Setup
    college = CollegePage(logged_in_page)
    
    # Action
    college.navigate_to_colleges()
    college.apply_fee_filter()
    college.apply_city_filter()
    
    # Assert (Add a check to ensure filters worked, e.g.)
    # expect(college.some_element).to_be_visible()

# --- TEST 2: Course Filters ---
def test_course_filters(logged_in_page):
    # Setup
    course = CoursePage(logged_in_page)
    
    # Action
    course.navigate_to_courses()
    course.apply_fee_filter()
    course.filter_by_location()
    
    # Assert
    # expect(course.some_result).to_be_visible()

# --- TEST 3: Profile Editing ---
def test_update_profile(logged_in_page):
    # Setup
    profile = ProfilePage(logged_in_page)
    
    # Action
    profile.navigate_to_my_profile()
    profile.edit_profile_info(
        name="J", 
        country="Bangladesh", 
        zip_code="641049", 
        year="2026"
    )

    # Assert
    expect(profile.name_input).to_have_value("J")
    expect(profile.zip_input).to_have_value("641049")
from playwright.sync_api import sync_playwright

def test_example():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=400)
        page = browser.new_page()

        # LOGIN 
        page.goto("https://app.futurx.app")
        page.wait_for_url("**/u/login**", timeout=60000)

        page.fill("input[name='username']", "sajeema2004@gmail.com")
        page.fill("input[name='password']", "Sajeema#2153045")
        page.click("text=Continue")
        # WAIT FOR SEARCH PAGE
        page.wait_for_url("**/search**", timeout=60000)

        # ------------------------------------------------
        # ENSURE COLLEGE TAB IS ACTIVE
        # ------------------------------------------------
        page.click("text=College")

        # ------------------------------------------------
        # FIND SEARCH BOX (FIRST VISIBLE TEXT INPUT)
        # ------------------------------------------------
        search_box = page.locator("input[type='text']").first
        search_box.wait_for(state="visible", timeout=60000)

        # TYPE COLLEGE NAME
        search_box.fill("")
        search_box.type("marshall", delay=150)

        # WAIT FOR DROPDOWN RESULT
        page.wait_for_selector("text=Marshall University", timeout=60000)
        # CLICK COLLEGE
        page.click("text=Marshall University")
         # HOLD BROWSER
        page.wait_for_timeout(15000)

        browser.close()

test_example()

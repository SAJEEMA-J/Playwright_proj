from playwright.sync_api import sync_playwright

def test_example():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://www.python.org/")
        print(page.title())
        page.wait_for_timeout(5000)
        browser.close()
test_example()

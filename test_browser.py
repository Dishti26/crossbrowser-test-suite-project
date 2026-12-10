from playwright.sync_api import sync_playwright


def test_website_opens():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto("https://example.com/")

        assert page.title() == "Example Domain"

        browser.close()


def test_page_content_is_visible():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto("https://example.com/")

        content = page.locator("body").inner_text()

        assert "This domain is for use in documentation examples" in content

        browser.close()


def test_website_link_works():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto("https://example.com/")

        link = page.locator("a").first

        assert link.is_visible()

        href = link.get_attribute("href")

        assert href is not None
        assert href.startswith("https://")

        browser.close()
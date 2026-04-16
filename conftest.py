import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        yield page
        context.close()
        browser.close()

# Screenshot on failure
@pytest.hookimpl(tryfirst=True)
def pytest_runtest_makereport(item, call):
    if call.failed:
        page = item.funcargs.get("page", None)
        if page:
            page.screenshot(path="screenshots/failure.png")
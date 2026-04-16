from pages.login_page import LoginPage

def test_login(page):
    page.goto("https://demoqa.com")

    login = LoginPage(page)
    login.login("naved")

    assert login.is_logged_in()
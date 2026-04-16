from pages.registration_page import RegistrationPage
from playwright.sync_api import expect

def test_registration(page):
    page.goto("https://demoqa.com/automation-practice-form")

    reg = RegistrationPage(page)
    reg.register_user("Naved", "Sayyad", "test@test.com")

    expect(reg.verify_success()).to_be_visible()
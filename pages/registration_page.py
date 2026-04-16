from pages.base_page import BasePage

class RegistrationPage(BasePage):

    def register_user(self, fname, lname, email):
        self.page.fill("#firstName", fname)
        self.page.fill("#lastName", lname)
        self.page.fill("#userEmail", email)
        self.page.click("#submit")

    def verify_success(self):
        return self.page.locator("text=Thanks for submitting the form")
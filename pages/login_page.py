class LoginPage:

    def __init__(self, page):
        self.page = page

    def login(self, username):
        self.page.evaluate(f"localStorage.setItem('user','{username}')")

    def is_logged_in(self):
        return self.page.evaluate("localStorage.getItem('user')") is not None
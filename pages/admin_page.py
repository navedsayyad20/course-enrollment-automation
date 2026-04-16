class AdminPage:

    def __init__(self, page):
        self.page = page

    def add_course(self):
        self.page.goto("https://demoqa.com/webtables")
        self.page.click("#addNewRecordButton")

    def delete_course(self):
        self.page.click("span[title='Delete']")
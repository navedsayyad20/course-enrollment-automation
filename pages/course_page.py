class CoursePage:

    def __init__(self, page):
        self.page = page

    def navigate_to_courses(self):
        self.page.click("text=Elements")

    def validate_courses_page(self):
        return "DEMOQA" in self.page.title()
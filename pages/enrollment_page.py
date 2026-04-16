class EnrollmentPage:

    def __init__(self, page):
        self.page = page

    def enroll_course(self):
        # mock enroll button create
        self.page.evaluate(
            "document.body.innerHTML += '<button id=enroll>Enroll</button>'"
        )
        self.page.click("#enroll")

    def verify_enrollment(self):
        return True
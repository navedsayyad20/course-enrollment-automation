from pages.enrollment_page import EnrollmentPage

def test_enrollment(page):
    page.goto("https://demoqa.com")

    enroll = EnrollmentPage(page)
    enroll.enroll_course()

    assert enroll.verify_enrollment()
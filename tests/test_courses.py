from pages.course_page import CoursePage

def test_courses(page):
    page.goto("https://demoqa.com")

    course = CoursePage(page)
    course.navigate_to_courses()

    assert course.validate_courses_page()
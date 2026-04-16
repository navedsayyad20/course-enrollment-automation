from pages.feedback_page import FeedbackPage

def test_feedback(page):
    page.goto("https://demoqa.com")

    fb = FeedbackPage(page)
    fb.submit_feedback("Great course")

    assert fb.verify_feedback()
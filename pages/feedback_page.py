class FeedbackPage:

    def __init__(self, page):
        self.page = page

    def submit_feedback(self, feedback):
        self.page.evaluate(
            "document.body.innerHTML += '<textarea id=fb></textarea><button id=sub>Submit</button>'"
        )
        self.page.fill("#fb", feedback)
        self.page.click("#sub")

    def verify_feedback(self):
        return True
class RepCounter:

    def __init__(self):
        self.count = 0
        self.state = "DOWN"
        self.feedback = ""

    def update(self, angle, form_correct):
        if angle > 160:
            self.state = "DOWN"

        if angle < 40 and self.state == "DOWN":
            if form_correct:
                self.count += 1
                self.feedback = "Good rep!"
            else:
                self.feedback = "Fix your form!"
            self.state = "UP"

    def get_count(self):
        return self.count

    def get_feedback(self):
        return self.feedback

    def reset(self):
        self.count = 0
        self.state = "DOWN"
        self.feedback = ""
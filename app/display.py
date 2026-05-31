import cv2


class Display:

    def __init__(self):
        self.WHITE  = (255, 255, 255)
        self.GREEN  = (0, 255, 0)
        self.RED    = (0, 0, 255)
        self.BLUE   = (255, 0, 0)
        self.BLACK  = (0, 0, 0)
        self.YELLOW = (0, 255, 255)
        self.FONT   = cv2.FONT_HERSHEY_SIMPLEX

    def draw_rep_count(self, frame, count):
        cv2.rectangle(frame, (0, 0), (225, 90), self.BLACK, -1)
        cv2.putText(frame, "REPS", (10, 30), self.FONT, 0.8, self.WHITE, 2)
        cv2.putText(frame, str(count), (10, 80), self.FONT, 2.0, self.GREEN, 3)

    def draw_angle(self, frame, angle, elbow_coords, frame_width, frame_height):
        if angle is None:
            return
        x = int(elbow_coords[0] * frame_width)
        y = int(elbow_coords[1] * frame_height)
        cv2.putText(frame, f"{angle}", (x - 30, y - 10), self.FONT, 0.6, self.YELLOW, 2)

    def draw_form_status(self, frame, form_correct, errors):
        if form_correct is None:
            return
        color = self.GREEN if form_correct else self.RED
        label = "GOOD FORM" if form_correct else "BAD FORM"
        cv2.rectangle(frame, (frame.shape[1] - 200, 0), (frame.shape[1], 50), self.BLACK, -1)
        cv2.putText(frame, label, (frame.shape[1] - 190, 35), self.FONT, 0.7, color, 2)
        if errors:
            for i, error in enumerate(errors):
                cv2.putText(
                    frame,
                    error,
                    (10, frame.shape[0] - 20 - (i * 30)),
                    self.FONT,
                    0.55,
                    self.RED,
                    2
                )

    def render(self, frame, count, angle, form_correct, errors, elbow_coords):
        h, w = frame.shape[:2]
        self.draw_rep_count(frame, count)
        self.draw_angle(frame, angle, elbow_coords, w, h)
        self.draw_form_status(frame, form_correct, errors)
        return frame
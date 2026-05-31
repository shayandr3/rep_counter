class FormChecker:
#cheching if user have correct form while doing excersie to prevent injury and cheating
    def __init__(self):
        self.errors = []

    def check(self, shoulder, elbow, wrist):
        self.errors = []

        shoulder_x = shoulder[0]
        elbow_x = elbow[0]
        wrist_x = wrist[0]
        shoulder_y = shoulder[1]
        elbow_y = elbow[1]

        elbow_drift = abs(elbow_x - shoulder_x)
        if elbow_drift > 0.25:
            self.errors.append("Keep elbow at your side!")
        wrist_drift = abs(wrist_x - elbow_x)
        if wrist_drift>0.20:
            self.errors.append("Don't swing your wrist!")

        if elbow_y > shoulder_y + 0.45:
            self.errors.append("Keep your elbow still!")

        if len(self.errors) == 0:
            return True
        return False

    def get_errors(self):
        return self.errors
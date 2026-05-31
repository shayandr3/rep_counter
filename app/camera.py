import cv2
import mediapipe as mp

from core.angle_calculator import calculate_angle
from core.rep_counter import RepCounter
from core.form_checker import FormChecker

BaseOptions        = mp.tasks.BaseOptions
PoseLandmarker     = mp.tasks.vision.PoseLandmarker
PoseLandmarkerOpts = mp.tasks.vision.PoseLandmarkerOptions
VisionRunningMode  = mp.tasks.vision.RunningMode


class Camera:

    def __init__(self):
        self.cap = cv2.VideoCapture(0)

        options = PoseLandmarkerOpts(
            base_options=BaseOptions(
                model_asset_path="pose_landmarker_lite.task"
            ),
            running_mode=VisionRunningMode.VIDEO,
            min_pose_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )

        self.landmarker = PoseLandmarker.create_from_options(options)
        self.counter    = RepCounter()
        self.checker    = FormChecker()
        self.timestamp  = 0

    def process_frame(self, frame):
        self.timestamp += 1

        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=frame_rgb
        )

        results = self.landmarker.detect_for_video(mp_image, self.timestamp)

        if not results.pose_landmarks:
            return frame, None, None, None, None

        landmarks = results.pose_landmarks[0]

        shoulder = [landmarks[12].x, landmarks[12].y]
        elbow    = [landmarks[14].x, landmarks[14].y]
        wrist    = [landmarks[16].x, landmarks[16].y]

        if shoulder[0] == 0 and shoulder[1] == 0:
            return frame, None, None, None, None

        angle        = calculate_angle(shoulder, elbow, wrist)
        form_correct = self.checker.check(shoulder, elbow, wrist)
        errors       = self.checker.get_errors()

        self.counter.update(angle, form_correct)
        self._draw_landmarks(frame, landmarks, frame.shape[1], frame.shape[0])

        return frame, angle, form_correct, errors, elbow

    def _draw_landmarks(self, frame, landmarks, w, h):
        connections = [
            (11, 12), (11, 13), (13, 15),
            (12, 14), (14, 16), (11, 23),
            (12, 24), (23, 24)
        ]

        points = {}
        for i, lm in enumerate(landmarks):
            x = int(lm.x * w)
            y = int(lm.y * h)
            points[i] = (x, y)
            cv2.circle(frame, (x, y), 4, (0, 255, 0), -1)

        for start, end in connections:
            if start in points and end in points:
                cv2.line(frame, points[start], points[end], (0, 255, 0), 2)

    def get_count(self):
        return self.counter.get_count()

    def get_feedback(self):
        return self.counter.get_feedback()

    def release(self):
        self.landmarker.close()
        self.cap.release()
        cv2.destroyAllWindows()
import threading
import cv2

from app.camera import Camera
from app.display import Display
from api.routes.stats import set_references
import uvicorn
from api.main import app


def run_api():
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="warning")


def run_camera(cam, display):
    print("Rep Counter Started!")
    print("Press 'q' to quit")
    print("Press 'r' to reset rep count")

    while True:
        ret, frame = cam.cap.read()

        if not ret:
            print("Failed to read from camera")
            break

        frame = cv2.flip(frame, 1)

        processed_frame, angle, form_correct, errors, elbow = cam.process_frame(frame)

        if elbow is None:
            elbow = [0.5, 0.5]

        count = cam.get_count()

        final_frame = display.render(
            processed_frame,
            count,
            angle,
            form_correct,
            errors,
            elbow
        )

        cv2.imshow("Rep Counter", final_frame)

        key = cv2.waitKey(1) & 0xFF

        if key == ord('q'):
            break

        if key == ord('r'):
            cam.counter.reset()
            print("Rep count reset!")

    cam.release()
    print("Rep Counter Stopped")


def main():
    cam     = Camera()
    display = Display()

    set_references(cam.counter, cam.checker)

    api_thread = threading.Thread(target=run_api, daemon=True)
    api_thread.start()

    print("API running at http://localhost:8000")
    print("API docs at  http://localhost:8000/docs")

    run_camera(cam, display)


if __name__ == "__main__":
    main()
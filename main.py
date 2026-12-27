import argparse
import sys

import cv2

from gesture_classifier import GestureClassifier
from hand_detector import HandDetector


def main():
    parser = argparse.ArgumentParser(description="Preview webcam hand gestures.")
    parser.add_argument("--camera", type=int, default=0, help="OpenCV camera index")
    parser.add_argument("--desktop-controls", action="store_true",
                        help="Enable pointer control and Windows shortcuts")
    args = parser.parse_args()

    controls = None
    if args.desktop_controls:
        if sys.platform != "win32":
            parser.error("--desktop-controls requires Windows")
        from desktop_controls import DesktopControls
        controls = DesktopControls()

    capture = cv2.VideoCapture(args.camera)
    detector = None
    try:
        if not capture.isOpened():
            print(f"Could not open camera {args.camera}. Check camera permissions or use --camera.", file=sys.stderr)
            return 1

        detector = HandDetector(max_hands=2)
        classifier = GestureClassifier()
        window = "Hand Gesture Recognition"
        while True:
            success, frame = capture.read()
            if not success:
                print("Could not read a frame from the camera.", file=sys.stderr)
                return 1

            detector.find_hands(frame)
            landmarks = detector.get_landmarks()
            gesture = classifier.classify(landmarks)
            if controls:
                controls.update(landmarks, gesture)

            cv2.putText(frame, f"Gesture: {gesture} | Q to quit", (10, 35),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
            cv2.imshow(window, frame)
            if cv2.waitKey(1) & 0xFF in (ord("q"), 27):
                return 0
            if cv2.getWindowProperty(window, cv2.WND_PROP_VISIBLE) < 1:
                return 0
    finally:
        capture.release()
        if detector is not None:
            detector.close()
            cv2.destroyAllWindows()


if __name__ == "__main__":
    raise SystemExit(main())

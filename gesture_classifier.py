from math import isfinite


class GestureClassifier:
    def __init__(self):
        self.finger_tips = [8, 12, 16, 20]
        self.thumb_tip = 4

    def classify(self, landmarks):
        if not landmarks:
            return "No hand"

        if len(landmarks) != 1:
            return "Unknown"
        hand_landmarks = getattr(landmarks[0], "landmark", ())
        if len(hand_landmarks) != 21 or any(
            not isfinite(getattr(point, axis, float("nan")))
            for point in hand_landmarks for axis in ("x", "y")
        ):
            return "Unknown"
        if abs(hand_landmarks[5].x - hand_landmarks[17].x) < 0.025:
            return "Unknown"
        fingers = []

        # Use the palm's left–right orientation so either hand works upright.
        thumb_side = hand_landmarks[5].x - hand_landmarks[17].x
        thumb_extension = hand_landmarks[self.thumb_tip].x - hand_landmarks[3].x
        if thumb_side * thumb_extension > 0:
            fingers.append(1)
        else:
            fingers.append(0)

        # Other fingers
        for tip in self.finger_tips:
            if hand_landmarks[tip].y < hand_landmarks[tip - 2].y:
                fingers.append(1)
            else:
                fingers.append(0)

        total_fingers = sum(fingers)

        if total_fingers == 0:
            return "Rock"
        elif fingers == [0, 1, 1, 0, 0]:
            return "Scissors"
        elif fingers == [0, 1, 0, 0, 0]:
            return "Pointing"
        elif total_fingers >= 4:
            return "Open palm"
        else:
            return "Unknown"

import ctypes
from datetime import datetime
from time import monotonic

import pyautogui


class DesktopControls:
    def __init__(self):
        self.gesture = None
        self.changed_at = 0
        self.action_triggered = False
        self.pinched = False
        self.armed = False

    def update(self, landmarks, gesture):
        if gesture != self.gesture:
            self.armed = False
            self.gesture = gesture
            self.changed_at = monotonic()
            self.action_triggered = False

        if not landmarks or len(landmarks) != 1:
            self.armed = False
            self.pinched = False
            return

        if gesture == "Unknown":
            self.pinched = False
            return
        if gesture == "Pointing":
            if monotonic() - self.changed_at < 0.25:
                return
            hand = landmarks[0].landmark
            index_tip, thumb_tip = hand[8], hand[4]
            width, height = pyautogui.size()
            x = min(width - 2, max(1, int(index_tip.x * width)))
            y = min(height - 2, max(1, int(index_tip.y * height)))
            pyautogui.moveTo(x, y, _pause=False)
            gap = abs(index_tip.x - thumb_tip.x) + abs(index_tip.y - thumb_tip.y)
            if gap >= 0.07:
                self.armed = True
                self.pinched = False
            elif gap < 0.05 and self.armed and not self.pinched:
                pyautogui.click()
                self.pinched = True
            return

        self.pinched = False
        if self.action_triggered or monotonic() - self.changed_at < 0.8:
            return

        self.action_triggered = True
        if gesture == "Scissors":
            timestamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
            pyautogui.screenshot(f"gesture-screenshot-{timestamp}.png")
        elif gesture == "Rock":
            ctypes.windll.user32.LockWorkStation()
        elif gesture == "Open palm":
            pyautogui.hotkey("win", "down")

import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch
import sys
from gesture_classifier import GestureClassifier


def hand(up=()):
    points = [SimpleNamespace(x=.5, y=.5) for _ in range(21)]
    points[5].x, points[17].x = .7, .3
    for i in up:
        points[i].y = .2
    return [SimpleNamespace(landmark=points)]


class Gestures(unittest.TestCase):
    def test_shapes(self):
        classify = GestureClassifier().classify
        for tips, label in [((), "Rock"), ((8,), "Pointing"), ((8,12), "Scissors"),
                            ((8,12,16,20), "Open palm")]:
            self.assertEqual(classify(hand(tips)), label)

    def test_ambiguous(self):
        classify = GestureClassifier().classify
        self.assertEqual(classify([]), "No hand")
        self.assertEqual(classify(hand() * 2), "Unknown")
        sample = hand()
        sample[0].landmark[8].x = float("nan")
        self.assertEqual(classify(sample), "Unknown")

    def test_pointer_guard(self):
        gui = Mock()
        gui.size.return_value = (800, 600)
        with patch.dict(sys.modules, {"pyautogui": gui}):
            import desktop_controls
            controls = desktop_controls.DesktopControls()
            with patch.object(desktop_controls, "monotonic", side_effect=[0, .1, .3]):
                controls.update(hand((8,)), "Pointing")
                gui.moveTo.assert_not_called()
                controls.update(hand((8,)), "Pointing")
                gui.moveTo.assert_called_once()
                gui.click.assert_not_called()

    def test_click_requires_opening_first(self):
        import importlib
        gui = Mock()
        gui.size.return_value = (800, 600)
        with patch.dict(sys.modules, {"pyautogui": gui}):
            desktop = importlib.import_module("desktop_controls")
            controls = desktop.DesktopControls()
            with patch.object(desktop, "pyautogui", gui), patch.object(desktop, "monotonic", side_effect=[0, 0, 1, 2, 3, 4]):
                for gap in [0, 0, .12, .01, .01]:
                    sample = hand((8,))
                    sample[0].landmark[4].y = .2 + gap
                    controls.update(sample, "Pointing")
                gui.click.assert_called_once()

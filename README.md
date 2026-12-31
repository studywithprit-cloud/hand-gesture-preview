# Hand Gesture Recognition

[Read the classifier](gesture_classifier.py) · [Inspect the tests](test_gestures.py)

Can a few joint comparisons distinguish a pointing hand from scissors? This local Python prototype uses OpenCV for a webcam preview and MediaPipe to estimate 21 hand landmarks. The classifier compares each fingertip with a lower joint and checks thumb orientation against the palm.

## Try it without a camera

With Python 3.11, run `python -m unittest -v`. All four tests passed with synthetic landmarks and mocked desktop actions. No video is required.

| Extended fingers in the example | Result |
| --- | --- |
| None | Rock |
| Index | Pointing |
| Index and middle | Scissors |
| All four non-thumb fingers | Open palm |

The tests also cover ambiguous inputs and pointer safeguards. A rotated hand, occlusion or poor light can change the result. These tests provide no webcam accuracy estimate.

## Optional live preview

In a Python 3.11 virtual environment on Windows, run the following only with permission to use the camera.

```powershell
python -m pip install -r requirements.txt
python main.py
```

Press Q or Escape to exit. Leave desktop controls disabled. No original recording, personal photograph or screenshot is included.

## My contribution

I set up and ran the webcam program on my Windows laptop, tested gestures and recorded a working demonstration. Packaging, test changes and clip preparation were AI-assisted. The original coding split remains unconfirmed. This public version uses synthetic examples.

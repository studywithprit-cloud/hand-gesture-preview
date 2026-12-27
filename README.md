# Hand Gesture Preview

Use a local webcam preview to see how hand landmarks are converted into gesture labels.

**Python · MediaPipe · OpenCV**

## How it works

The detector extracts hand landmarks. The classifier applies geometric rules to the pose. Desktop actions are kept in a separate optional module.

## Run locally

Use Python 3.11 in an activated virtual environment for the pinned MediaPipe release. Start with preview mode only.

```powershell
python -m pip install -r requirements.txt
python main.py
```

## What to check

Hold one hand upright, change finger positions and watch the label. Select a different camera with `--camera 1`. Press Q or Escape to close the preview.

## Scope and limitations

Camera access is required. Leave `--desktop-controls` off for a preview. With controls active, a pinch can click, Scissors can save a screenshot, Rock can lock Windows and an open palm can minimize a window.

## Optional desktop integration

Desktop input requires PyAutoGUI and Pillow. Review the actions in [desktop_controls.py](desktop_controls.py) before opting in. Preview mode does not need those dependencies.

## Offline checks

Run python -m unittest -v with Python 3.11. These tests use synthetic landmarks and mocked pointer calls. They never open a camera. The classifier rejects incomplete, nonfinite or ambiguous landmarks. In desktop mode pointing must persist for 250 ms before moving the pointer. Generated gesture screenshots are ignored by Git.

## Verification

Run python -m unittest with synthetic landmarks. Pointer clicks require a visible gap between index finger and thumb before pinching. Losing tracking disarms clicks. Preview mode remains the default.

# Multiple Object Tracking (MOT) Experiments

Implements and compares multiple object tracking techniques including background subtraction, optical flow, and YOLO-based tracking/counting.

## Project Structure

```
multiple_object_tracking/
├── notebook/
│   ├── MOT.ipynb                             # Main MOT implementation
│   ├── multiple_object_tracking_methods.ipynb # MOT methods overview
│   └── YOLO26_Vehicle_Counting.ipynb         # YOLO vehicle counting
├── sample/                                    # Test videos
├── archive/cvf/                               # CVF coursework notebooks
├── output/                                    # Result videos
└── results/                                   # Analysis results
```

## Methods

| Method | Description |
|---|---|
| Background Subtraction | Frame differencing for motion detection |
| Optical Flow | Motion estimation between frames |
| YOLO + Tracking | Deep detection with tracking-by-detection |
| Vehicle Counting | YOLO-based ROI counting for traffic |

## Requirements

- `opencv-python`, `numpy`, `matplotlib`
- `ultralytics` (for YOLO)

## How to Run

1. Open notebooks in `notebook/`.
2. Ensure sample videos are in `sample/`.
3. Run cells sequentially.

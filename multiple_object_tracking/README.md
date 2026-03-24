# Multiple Object Tracking Experiments

This folder has been refactored to follow the same clean layout as `single_object_tracking`.
It now has 2 focused demos:
- People/Object Tracking on `people_tracking.mp4`
- Vehicle Counting on `traffic.mp4`

## Project Structure

```
multiple_object_tracking/
├── notebook/
│   ├── multiple_object_tracking_methods.ipynb   # Main notebook (tracking + counting)
│   ├── MOT.ipynb                                 # Legacy MOT notebook (kept for reference)
│   └── YOLO26_Vehicle_Counting.ipynb             # Legacy notebook (kept for reference)
├── sample/
│   ├── people_tracking.mp4
│   └── traffic.mp4
├── output/                                       # Tracking/Counting outputs (.mp4)
├── results/                                      # Preview images (sample/output snapshots)
│   ├── people_tracking_bytetrack_preview.png
│   ├── people_tracking_botsort_preview.png
│   ├── traffic_preview.png
│   └── traffic_counting_preview.png
├── archive/
│   └── cvf/
│       ├── CVF-Object Tracking-Problem.ipynb
│       └── CVF-Object Tracking-Solution.ipynb
└── README.md
```

## Important Parts

1. `notebook/multiple_object_tracking_methods.ipynb`
- Main notebook to run MOT end-to-end.
- Tracking methods included:
  - YOLO + ByteTrack (Ultralytics tracker)
  - YOLO + BoT-SORT (Ultralytics tracker)
- Counting demo:
  - YOLO + ByteTrack ID persistence + line crossing (`in/out`).
- Exports videos in VSCode/browser-friendly format.

2. `sample/`
- Centralized input videos for experiments.

3. `output/`
- Destination of all generated tracking videos.

4. `results/`
- Stores preview frames for quick visual comparison.

5. `archive/cvf/`
- CVF problem/solution notebooks are preserved but isolated, as requested.

## Requirements

- `opencv-contrib-python-headless`
- `numpy`
- `matplotlib`
- `IPython`
- `ultralytics`
- `ffmpeg` (recommended for H.264 + faststart conversion)

## How to Run

1. Open `notebook/multiple_object_tracking_methods.ipynb`.
2. Run setup cells.
3. Select sample video and target classes in config cell.
4. Run method cells to export outputs into `output/`.
5. Use generated previews in `results/` for quick checking.

## Output Layout

- `output/people_tracking_bytetrack.mp4`: people/object tracking output (ByteTrack).
- `output/people_tracking_botsort.mp4`: people/object tracking output (BoT-SORT).
- `output/traffic_counting.mp4`: traffic counting output (line-crossing demo).
- `results/*_preview.png`: quick snapshots for report/README.

## Quick Preview From Output

Use this cell in notebook to read output videos and preview directly:

```python
from pathlib import Path
from IPython.display import Video, display, Image

OUTPUT_DIR = Path("../output")
RESULTS_DIR = Path("../results")

tracking_outputs = [
    OUTPUT_DIR / "people_tracking_bytetrack.mp4",
    OUTPUT_DIR / "people_tracking_botsort.mp4",
]

counting_outputs = [
    OUTPUT_DIR / "traffic_counting.mp4",
]

print("Tracking outputs:")
for p in tracking_outputs:
    print("-", p, "exists=", p.exists())
    if p.exists():
        display(Video(str(p), embed=False, width=520))

print("Counting outputs:")
for p in counting_outputs:
    print("-", p, "exists=", p.exists())
    if p.exists():
        display(Video(str(p), embed=False, width=520))

for img in sorted(RESULTS_DIR.glob("*_preview.png")):
    display(Image(filename=str(img), width=520))
```

## Sample Previews

**people_tracking.mp4**

![people_tracking_bytetrack_preview](results/people_tracking_bytetrack_preview.png)

![people_tracking_botsort_preview](results/people_tracking_botsort_preview.png)

**traffic.mp4**

![traffic_preview](results/traffic_preview.png)

![traffic_counting_preview](results/traffic_counting_preview.png)

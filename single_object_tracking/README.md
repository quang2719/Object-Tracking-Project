# Single Object Tracking Experiments

This project provides practical single-object tracking experiments on a Falcon Heavy model rocket video.
The workflow uses a manually defined bounding box in frame 0 (no object detector), then tracks the target with multiple methods and exports comparable result videos.

## Project Structure

```
single_object_tracking/
├── notebook/
│   ├── single_object_tracking_3_methods.ipynb   # Main notebook (Template, Histogram, MeanShift, CSRT, ROMTrack)
│   └── frame0_preview.jpg                       # Frame-0 visual reference
├── sample/
│   ├── Falcon Heavy Model Rocket.mp4            # Active test video (trimmed to 0-17s)
│   └── Falcon Heavy Model Rocket_full_backup.mp4# Original full video backup
├── output/                                      # Exported tracking videos
│   ├── template_matching.mp4
│   ├── histogram_matching.mp4
│   ├── mean_shift.mp4
│   ├── csrt.mp4
│   └── romtrack.mp4
├── results/                                     # Preview images extracted from output videos
│   ├── template_preview.png
│   ├── histogram_preview.png
│   ├── meanshift_preview.png
│   ├── csrt_preview.png
│   └── romtrack_preview.png
├── ROMTrack/                                    # Cloned ROMTrack source for deep tracking inference
└── README.md
```

## Tracking Methods

| Method | Category | Key Idea |
|---|---|---|
| Template Matching | Classical | Search local region by template similarity (NCC/SSD). |
| Histogram Matching | Classical | Match color distribution (Bhattacharyya coefficient) in a search neighborhood. |
| Mean Shift | Classical | Histogram backprojection + iterative mode seeking. |
| CSRT | Classical (OpenCV) | Discriminative correlation filter with better robustness to scale/appearance changes. |
| ROMTrack | Deep SOT | Transformer-based robust object modeling (ICCV 2023). |

## Requirements

Core notebook dependencies:

- `opencv-contrib-python-headless`
- `numpy`
- `matplotlib`
- `IPython`

Additional dependencies for ROMTrack inference:

- `torch` (CUDA recommended)
- `timm`
- `yacs`
- `easydict`
- `einops`
- `lmdb`
- `tensorboardX`

## How to Run

1. Open `notebook/single_object_tracking_3_methods.ipynb`.
2. Run setup cells.
3. Review frame 0 and adjust `INIT_BBOX` if needed.
4. Set `APPROVED_BBOX`.
5. Run tracking cells to export videos for each method.

All result videos are saved into `output/`.

## Results (Current 0-17s Test Clip)

All videos are 17.0s, 720x1280, 30 FPS, H.264.

### Template Matching
Video: [`output/template_matching.mp4`](output/template_matching.mp4)

![template_preview](results/template_preview.png)

### Histogram Matching
Video: [`output/histogram_matching.mp4`](output/histogram_matching.mp4)

![histogram_preview](results/histogram_preview.png)

### Mean Shift
Video: [`output/mean_shift.mp4`](output/mean_shift.mp4)

![meanshift_preview](results/meanshift_preview.png)

### CSRT
Video: [`output/csrt.mp4`](output/csrt.mp4)

![csrt_preview](results/csrt_preview.png)

### ROMTrack
Video: [`output/romtrack.mp4`](output/romtrack.mp4)

![romtrack_preview](results/romtrack_preview.png)

## Notes

- The active sample video is intentionally trimmed to remove the explosion tail section.
- The original full-length sample remains available as `sample/Falcon Heavy Model Rocket_full_backup.mp4`.

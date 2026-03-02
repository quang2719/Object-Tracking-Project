# Histogram of Oriented Gradients (HOG) Experiments

This project provides a set of experiments and visualizations for understanding image gradients, which are the fundamental building blocks of the **Histogram of Oriented Gradients (HOG)** feature descriptor used in computer vision and object detection.

## Project Structure

```
histogram_oriented_gradient/
├── notebook/
│   ├── gradient_experiment.ipynb          # Grayscale gradient computation
│   └── gradient_experiment_color.ipynb    # Color (per-channel RGB) gradient computation
├── sample/                                # Sample images for testing
│   ├── cat.jpg
│   ├── elephan.webp
│   ├── natural_resources.jpg
│   └── river.jpg
├── results/                               # Generated output images
└── README.md
```

## Implementation Details

The notebooks implement gradient computation using the **Central Difference** formula:

- **Horizontal Gradient (Gx):** `Gx(x, y) = I(x+1, y) - I(x-1, y)`
- **Vertical Gradient (Gy):** `Gy(x, y) = I(x, y+1) - I(x, y-1)`
- **Gradient Magnitude (G):** `G = sqrt(Gx² + Gy²)`

### Notebooks
| Notebook | Description |
|---|---|
| `gradient_experiment.ipynb` | Converts image to **grayscale** first, then computes Gx, Gy, Magnitude on a single channel. |
| `gradient_experiment_color.ipynb` | Computes Gx, Gy, Magnitude **on each RGB channel independently**, producing color gradient maps. |

## Requirements

- `opencv-python` (cv2)
- `numpy`
- `matplotlib`

## How to Run

1. Navigate to the `notebook/` directory.
2. Open either `gradient_experiment.ipynb` or `gradient_experiment_color.ipynb` using Jupyter Notebook or JupyterLab.
3. Run the cells to see the results on the provided sample images.

## Results

### Grayscale Gradient Experiment

Each row shows: **Original → |Gx| → |Gy| → Magnitude** (all in grayscale).

**cat.jpg**
![cat_gray](results/cat_gray.png)

**elephan.webp**
![elephan_gray](results/elephan_gray.png)

**natural_resources.jpg**
![natural_resources_gray](results/natural_resources_gray.png)

**river.jpg**
![river_gray](results/river_gray.png)

---

### Color Gradient Experiment

Gradients are computed independently on each R, G, B channel, producing colored edge maps.

**cat.jpg**
![cat_color](results/cat_color.png)

**elephan.webp**
![elephan_color](results/elephan_color.png)

**natural_resources.jpg**
![natural_resources_color](results/natural_resources_color.png)

**river.jpg**
![river_color](results/river_color.png)

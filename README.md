# 🎯 Object Tracking Project

A comprehensive computer vision project progressively exploring object tracking — from image gradient fundamentals to advanced single and multiple object tracking.

## 📁 Project Structure

```
Object-Tracking-Project/
├── histogram_oriented_gradient/    # Phase 1: HOG gradient fundamentals
├── single_object_tracking/         # Phase 2: Single object tracking (5 methods)
├── multiple_object_tracking/       # Phase 3: Multi-object tracking & counting
└── README.md
```

## 🔬 Phase 1: Histogram of Oriented Gradients

Image gradient computation using central difference — the building block for HOG feature descriptors.

- Gradient computation (Gx, Gy, Magnitude)
- Grayscale vs. color gradient analysis

📂 [View HOG Experiments →](histogram_oriented_gradient/)

## 🎯 Phase 2: Single Object Tracking

5 tracking methods compared on a Falcon Heavy rocket video:

| Method | Category |
|---|---|
| Template Matching | Classical |
| Histogram Matching | Classical |
| Mean Shift | Classical |
| CSRT | Classical (OpenCV) |
| ROMTrack | Deep Learning (ICCV 2023) |

📂 [View SOT Experiments →](single_object_tracking/)

## 🚗 Phase 3: Multiple Object Tracking

Multi-object tracking and YOLO-based vehicle counting for traffic analysis.

📂 [View MOT Experiments →](multiple_object_tracking/)

## 🛠️ Technologies

Python, OpenCV, NumPy, Matplotlib, PyTorch, Ultralytics (YOLO), ROMTrack

## 🚀 Getting Started

```bash
git clone https://github.com/quang2719/Object-Tracking-Project.git
pip install opencv-contrib-python-headless numpy matplotlib
```

Open Jupyter notebooks in each phase directory.

## 📄 License

This project is for educational and research purposes.

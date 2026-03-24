# Object Detection & Tracking Playground

Repo này tổng hợp các bài thực nghiệm theo lộ trình từ cơ bản đến ứng dụng:
- Tính gradient ảnh và HOG.
- Single Object Tracking (SOT).
- Multiple Object Tracking (MOT) và Vehicle Counting.

Mục tiêu là ưu tiên tính thực nghiệm: dễ chạy, dễ so sánh, có video output và preview trực quan.

## Cấu Trúc Repo

```text
object_detection/
├── histogram_oriented_gradient/   # Demo gradient, magnitude, HOG trực quan
├── single_object_tracking/        # Theo dõi 1 đối tượng (classical + modern tracker)
├── multiple_object_tracking/      # MOT + đếm phương tiện qua line
├── requirements.txt
└── README.md
```

## Điểm Nhấn: Multiple Object Tracking & Counting

Thư mục [`multiple_object_tracking/`](multiple_object_tracking/) hiện là trọng tâm chính với 2 bài toán tách bạch:

1. `people_tracking.mp4` cho Multi-Object Tracking  
Phương pháp:
- YOLO + ByteTrack
- YOLO + BoT-SORT

Output:
- `multiple_object_tracking/output/people_tracking_bytetrack.mp4`
- `multiple_object_tracking/output/people_tracking_botsort.mp4`

2. `traffic.mp4` cho Vehicle Counting  
Pipeline:
- YOLO detection + tracking ID (ByteTrack)
- 1 đường ngang (line crossing)
- Đếm `in/out` theo hướng cắt line

Output:
- `multiple_object_tracking/output/traffic_counting.mp4`

Notebook chính:
- [`multiple_object_tracking/notebook/multiple_object_tracking_methods.ipynb`](multiple_object_tracking/notebook/multiple_object_tracking_methods.ipynb)

## Preview Kết Quả MOT/Counting

People Tracking (ByteTrack):

![people_tracking_bytetrack_preview](multiple_object_tracking/results/people_tracking_bytetrack_preview.png)

People Tracking (BoT-SORT):

![people_tracking_botsort_preview](multiple_object_tracking/results/people_tracking_botsort_preview.png)

Traffic Counting:

![traffic_counting_preview](multiple_object_tracking/results/traffic_counting_preview.png)

## Các Phần Còn Lại

- [`histogram_oriented_gradient/`](histogram_oriented_gradient/): nền tảng gradient/HOG.
- [`single_object_tracking/`](single_object_tracking/): các phương pháp SOT cổ điển + nâng cao.

## Chạy Nhanh

```bash
pip install -r requirements.txt
```

Sau đó mở notebook theo từng thư mục để chạy thực nghiệm.


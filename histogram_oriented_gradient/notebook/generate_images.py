import cv2
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path

SAMPLE_DIR = Path('../sample')
RESULTS_DIR = Path('../results')
RESULTS_DIR.mkdir(exist_ok=True)

def adaptive_resize_keep_ratio(image, max_dim=900):
    h, w = image.shape[:2]
    longest = max(h, w)
    if longest <= max_dim:
        return image
    scale = max_dim / float(longest)
    new_w = int(round(w * scale))
    new_h = int(round(h * scale))
    return cv2.resize(image, (new_w, new_h), interpolation=cv2.INTER_AREA)

def compute_gradients(gray_float):
    gx = np.zeros_like(gray_float, dtype=np.float32)
    gy = np.zeros_like(gray_float, dtype=np.float32)
    gx[:, 1:-1] = gray_float[:, 2:] - gray_float[:, :-2]
    gy[1:-1, :] = gray_float[2:, :] - gray_float[:-2, :]
    mag = np.sqrt(gx ** 2 + gy ** 2)
    return gx, gy, mag

def compute_gradients_color(rgb_float):
    gx = np.zeros_like(rgb_float, dtype=np.float32)
    gy = np.zeros_like(rgb_float, dtype=np.float32)
    gx[:, 1:-1, :] = rgb_float[:, 2:, :] - rgb_float[:, :-2, :]
    gy[1:-1, :] = rgb_float[2:, :, :] - rgb_float[:-2, :, :]
    mag = np.sqrt(gx ** 2 + gy ** 2)
    return gx, gy, mag

def normalize_for_display(arr):
    arr = np.asarray(arr, dtype=np.float32)
    arr_min = arr.min()
    arr_max = arr.max()
    if arr_max - arr_min < 1e-8:
        return np.zeros_like(arr)
    return (arr - arr_min) / (arr_max - arr_min)

def save_grayscale_experiment(image_name):
    image_path = SAMPLE_DIR / image_name
    bgr = cv2.imread(str(image_path), cv2.IMREAD_COLOR)
    if bgr is None: return
    bgr = adaptive_resize_keep_ratio(bgr)
    rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY).astype(np.float32)
    gx, gy, mag = compute_gradients(gray)
    
    fig, axes = plt.subplots(1, 4, figsize=(15, 4))
    axes[0].imshow(rgb); axes[0].set_title('Original'); axes[0].axis('off')
    axes[1].imshow(normalize_for_display(np.abs(gx)), cmap='gray'); axes[1].set_title('|Gx|'); axes[1].axis('off')
    axes[2].imshow(normalize_for_display(np.abs(gy)), cmap='gray'); axes[2].set_title('|Gy|'); axes[2].axis('off')
    axes[3].imshow(normalize_for_display(mag), cmap='gray'); axes[3].set_title('Magnitude'); axes[3].axis('off')
    
    plt.savefig(RESULTS_DIR / f"{image_path.stem}_gray.png", bbox_inches='tight')
    plt.close()

def save_color_experiment(image_name):
    image_path = SAMPLE_DIR / image_name
    bgr = cv2.imread(str(image_path), cv2.IMREAD_COLOR)
    if bgr is None: return
    bgr = adaptive_resize_keep_ratio(bgr)
    rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB).astype(np.float32)
    gx, gy, mag = compute_gradients_color(rgb)
    
    fig, axes = plt.subplots(1, 4, figsize=(15, 4))
    axes[0].imshow(normalize_for_display(rgb)); axes[0].set_title('Original'); axes[0].axis('off')
    axes[1].imshow(normalize_for_display(np.abs(gx))); axes[1].set_title('|Gx| (Color)'); axes[1].axis('off')
    axes[2].imshow(normalize_for_display(np.abs(gy))); axes[2].set_title('|Gy| (Color)'); axes[2].axis('off')
    axes[3].imshow(normalize_for_display(mag)); axes[3].set_title('Magnitude (Color)'); axes[3].axis('off')
    
    plt.savefig(RESULTS_DIR / f"{image_path.stem}_color.png", bbox_inches='tight')
    plt.close()

if __name__ == "__main__":
    images = ['cat.jpg', 'elephan.webp', 'natural_resources.jpg', 'river.jpg']
    for img in images:
        print(f"Processing {img}...")
        save_grayscale_experiment(img)
        save_color_experiment(img)
    print("Done.")

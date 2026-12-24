from typing import Any
import numpy as np
from PIL import Image

COLOR_NAMES = {
    "Black": (25, 25, 25),
    "White": (245, 245, 245),
    "Cream": (232, 216, 196),
    "Burgundy": (86, 28, 36),
    "Maroon": (109, 41, 50),
    "Navy": (28, 42, 74),
    "Grey": (128, 128, 128),
    "Brown": (120, 82, 54),
}

CATEGORIES = [
    "Shirt",
    "Kurta",
    "Shalwar Kameez",
    "Kurti",
    "Trousers",
    "Jeans",
    "Blazer",
    "Footwear",
]


def rgb_to_color_name(rgb: list[int]) -> str:
    arr = np.array(rgb, dtype=np.float32)
    best_name = "Neutral"
    best_dist = float("inf")
    for name, ref in COLOR_NAMES.items():
        dist = float(np.linalg.norm(arr - np.array(ref, dtype=np.float32)))
        if dist < best_dist:
            best_dist = dist
            best_name = name
    return best_name


def extract_dominant_rgb(image: Image.Image) -> list[int]:
    small = image.convert("RGB").resize((120, 120))
    arr = np.array(small, dtype=np.float32).reshape(-1, 3)
    mean_rgb = arr.mean(axis=0).round().astype(int)
    return mean_rgb.tolist()


def analyze_garment_basic(image: Image.Image, manual_category: str = "Shirt", style: str = "Casual") -> dict[str, Any]:
    rgb = extract_dominant_rgb(image)
    color = rgb_to_color_name(rgb)
    return {
        "category": manual_category,
        "color": color,
        "rgb": rgb,
        "style": style,
    }

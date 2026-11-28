"""Contour detection within a bounding box region.

Uses OpenCV to detect the bone outline inside a user-drawn rectangle.
Returns the contour polygon, area, and centroid.
"""

import logging
from typing import Any

import cv2
import numpy as np

logger = logging.getLogger(__name__)


def detect_contour(
    image_bytes: bytes,
    x: int,
    y: int,
    w: int,
    h: int,
) -> dict[str, Any]:
    """Detect the dominant contour inside a bounding box.

    Decodes image, crops to bbox, applies threshold + contour detection,
    returns the largest contour in absolute image coordinates.

    Args:
        image_bytes: JPEG image bytes.
        x: Bounding box left.
        y: Bounding box top.
        w: Bounding box width.
        h: Bounding box height.

    Returns:
        Dict with contour points, area_px, centroid, bbox.
    """
    arr = np.frombuffer(image_bytes, dtype=np.uint8)
    img = cv2.imdecode(arr, cv2.IMREAD_GRAYSCALE)
    if img is None:
        return {"error": "decode_failed"}

    ih, iw = img.shape
    # Clamp bbox to image bounds
    x0 = max(0, x)
    y0 = max(0, y)
    x1 = min(iw, x + w)
    y1 = min(ih, y + h)
    if x1 - x0 < 5 or y1 - y0 < 5:
        return {"error": "bbox_too_small"}

    crop = img[y0:y1, x0:x1]

    # Enhance contrast with CLAHE
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
    enhanced = clahe.apply(crop)

    # Blur then Otsu threshold
    blurred = cv2.GaussianBlur(enhanced, (5, 5), 0)
    _, binary = cv2.threshold(blurred, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    # Find contours
    contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        # Try inverted
        _, binary_inv = cv2.threshold(blurred, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
        contours, _ = cv2.findContours(binary_inv, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    if not contours:
        return {"error": "no_contour", "bbox": {"x": x0, "y": y0, "w": x1 - x0, "h": y1 - y0}}

    # Take largest contour by area
    largest = max(contours, key=cv2.contourArea)
    area = float(cv2.contourArea(largest))

    # Simplify contour: target 15-40 control points
    perimeter = cv2.arcLength(largest, True)
    epsilon = 0.002 * perimeter
    approx = cv2.approxPolyDP(largest, epsilon, True)
    # If too many points, increase epsilon; if too few, decrease
    if len(approx) > 50:
        epsilon = 0.004 * perimeter
        approx = cv2.approxPolyDP(largest, epsilon, True)
    elif len(approx) < 8:
        epsilon = 0.001 * perimeter
        approx = cv2.approxPolyDP(largest, epsilon, True)

    # Convert to absolute image coordinates
    points = []
    for pt in approx:
        px = int(pt[0][0]) + x0
        py = int(pt[0][1]) + y0
        points.append([px, py])

    # Centroid via moments
    M = cv2.moments(largest)
    if M["m00"] > 0:
        cx = int(M["m10"] / M["m00"]) + x0
        cy = int(M["m01"] / M["m00"]) + y0
    else:
        cx = x0 + (x1 - x0) // 2
        cy = y0 + (y1 - y0) // 2

    return {
        "contour": points,
        "area_px": round(area, 1),
        "centroid": {"x": cx, "y": cy},
        "bbox": {"x": x0, "y": y0, "w": x1 - x0, "h": y1 - y0},
        "n_points": len(points),
    }

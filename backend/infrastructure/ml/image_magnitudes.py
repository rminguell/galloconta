"""Magnitudes de la imagen original. Mismo cálculo que en la pipeline de galloconta-platform: cambiar en los dos sitios."""

import cv2
import numpy as np

BLUE_HUE = (90, 130)


def image_magnitudes(image: np.ndarray, boxes: list[tuple]) -> dict[str, float]:
    """`boxes`: (centro x, centro y, ancho, alto) en píxeles de la imagen. `crane_contrast`: diferencia de gris entre
    cada grulla y su entorno; `clutter` (fondo recargado) y `noise` se miden fuera de las cajas."""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    height, width = gray.shape
    background = np.ones(gray.shape, bool)
    contrasts = []
    for x, y, w, h in boxes:
        def window(scale: float) -> tuple[slice, slice]:
            return (slice(max(int(y - h * scale / 2), 0), min(int(np.ceil(y + h * scale / 2)), height)),
                    slice(max(int(x - w * scale / 2), 0), min(int(np.ceil(x + w * scale / 2)), width)))

        inside, around = gray[window(1)], gray[window(2)]
        background[window(1)] = False
        if around.size > inside.size > 0:
            ring = (around.sum(dtype=float) - inside.sum(dtype=float)) / (around.size - inside.size)
            contrasts.append(abs(float(inside.mean()) - ring))
    outside = background if background.any() else np.ones(gray.shape, bool)
    hue, saturation, _ = cv2.split(cv2.cvtColor(image, cv2.COLOR_BGR2HSV))
    blue = (hue >= BLUE_HUE[0]) & (hue <= BLUE_HUE[1]) & (saturation > 40)
    residual = cv2.absdiff(gray, cv2.medianBlur(gray, 3))
    return {
        "brightness": float(gray.mean()),
        "contrast": float(gray.std()),
        "sharpness": float(cv2.Laplacian(gray, cv2.CV_64F).var()),
        "crane_contrast": float(np.median(contrasts)) if contrasts else 0.0,
        "clutter": float((cv2.Canny(gray, 50, 150)[outside] > 0).mean()),
        "noise": float(residual[outside].mean()),
        "blue_sky": float(blue.mean()),
    }

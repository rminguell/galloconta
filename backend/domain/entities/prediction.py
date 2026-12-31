from dataclasses import dataclass, field


@dataclass
class PredictionResult:
    input_image_path: str
    output_image_path: str
    object_count: int
    # Cajas normalizadas [x_centro, y_centro, ancho, alto].
    boxes: list[list[float]] = field(default_factory=list)
    image_width: int = 0
    image_height: int = 0
    image_stats: dict[str, float] = field(default_factory=dict)

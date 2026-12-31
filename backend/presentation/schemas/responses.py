from pydantic import BaseModel


class PredictionResponse(BaseModel):
    input_image: str
    result_image: str
    object_count: int
    boxes: list[list[float]]
    image_width: int
    image_height: int


class FeedbackResponse(BaseModel):
    message: str

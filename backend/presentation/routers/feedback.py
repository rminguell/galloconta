import json
import uuid

from fastapi import APIRouter, Depends, Form, UploadFile
from fastapi.responses import JSONResponse

from backend.application.use_cases.submit_feedback import SubmitFeedbackUseCase
from backend.core.config import settings
from backend.presentation.dependencies import get_submit_feedback_use_case

router = APIRouter()


def _invalid() -> JSONResponse:
    return JSONResponse(content={"message": "Invalid data"}, status_code=400)


@router.post("/feedback")
async def feedback(
    like: bool = Form(),
    param_1: float = Form(ge=0, le=100),
    param_2: float = Form(ge=0, le=100),
    recalculations: int = Form(default=0, ge=0, le=1000),
    image_width: int = Form(ge=1),
    image_height: int = Form(ge=1),
    boxes: str = Form(max_length=300_000),
    image_stats: str = Form(max_length=2_000),
    file: UploadFile | None = None,
    use_case: SubmitFeedbackUseCase = Depends(get_submit_feedback_use_case),
):
    try:
        parsed = [[float(v) for v in box] for box in json.loads(boxes)]
        stats = {str(name): float(value) for name, value in json.loads(image_stats).items()}
    except (ValueError, TypeError, AttributeError):
        return _invalid()
    if len(parsed) > settings.MAX_DETECTION or any(len(box) != 4 for box in parsed):
        return _invalid()

    image = None
    if file and not like:
        if not (file.content_type or "").startswith("image/"):
            return _invalid()
        image = await file.read()
        if len(image) > settings.MAX_FEEDBACK_BYTES:
            return _invalid()

    event = {
        "id": str(uuid.uuid4()),
        "like": like,
        "model": settings.MODEL_NAME,
        "conf": round(1 - param_1 / 100, 2),
        "iou": round(1 - param_2 / 100, 2),
        "count": len(parsed),
        "image_width": image_width,
        "image_height": image_height,
        "recalculations": recalculations,
        "boxes": parsed,
        "image": stats,
    }
    success, message = use_case.execute(event, image, file.filename if file else "")

    if success:
        return {"message": message}
    return JSONResponse(content={"message": message}, status_code=500)

from backend.domain.ports.storage import FeedbackStorage


class SubmitFeedbackUseCase:
    def __init__(self, feedback_storage: FeedbackStorage):
        self._feedback_storage = feedback_storage

    def execute(self, event: dict, image: bytes | None, file_name: str) -> tuple[bool, str]:
        """El voto se registra siempre, sin la foto. La foto solo se guarda si es negativo."""
        self._feedback_storage.record(event)

        if event["like"] or not image:
            return True, "Feedback received."

        if self._feedback_storage.upload(image, file_name, event["conf"], event["iou"]):
            return True, "Feedback received and file uploaded."
        return False, "Feedback received, but file could not be uploaded."

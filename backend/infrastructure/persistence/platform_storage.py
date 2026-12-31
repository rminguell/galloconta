import os

import httpx


class PlatformFeedbackStorage:
    def upload(self, content: bytes, file_name: str, conf: float, iou: float) -> bool:
        return self._post(
            "/api/upload",
            files={"photos": (file_name, content, "image/jpeg")},
            data={"conf": str(conf), "iou": str(iou), "feedback": "negative"},
        )

    def record(self, event: dict) -> bool:
        return self._post("/api/telemetry", json=event)

    def _post(self, path: str, **request) -> bool:
        try:
            response = httpx.post(
                f"{os.getenv('PLATFORM_API_URL')}{path}",
                headers={"Authorization": f"Bearer {os.getenv('PLATFORM_API_TOKEN')}"},
                timeout=30.0,
                **request,
            )
            return response.status_code == 200
        except Exception:
            return False

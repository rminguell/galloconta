import os
import time


class LocalFileStorage:
    def remove_older_than(self, folder_path: str, seconds: int) -> None:
        limit = time.time() - seconds
        for entry in os.scandir(folder_path):
            try:
                if entry.is_file() and entry.stat().st_mtime < limit:
                    os.remove(entry.path)
            except FileNotFoundError:
                pass

    def save_file(self, file_path: str, content: bytes) -> None:
        with open(file_path, "wb") as f:
            f.write(content)

    def ensure_folder_exists(self, folder_path: str) -> None:
        os.makedirs(folder_path, exist_ok=True)

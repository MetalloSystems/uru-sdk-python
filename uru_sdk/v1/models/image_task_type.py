from enum import Enum


class ImageTaskType(str, Enum):
    IMAGE_CREATE = "image.create"

    def __str__(self) -> str:
        return str(self.value)

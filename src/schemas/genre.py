from datetime import datetime
from uuid import UUID

from src.schemas.base import BaseSchema


class BaseGenreSchema(BaseSchema):
    """Базовые поля жанра для всех схем"""

    name: str
    description: str | None


class CreateGenreSchema(BaseGenreSchema):
    """Схема для создания жанра"""


class UpdateGenreSchema(BaseGenreSchema):
    """Схема для создания жанра"""

    name: str | None = None  # type: ignore[assignment]
    description: str | None = None  # type: ignore[assignment]


class ReadGenreSchema(BaseGenreSchema):
    """Схема для жанра"""

    id: UUID


class DetailReadGenreSchema(BaseGenreSchema):
    """Детальная схема для жанра"""

    id: UUID
    created_at: datetime
    updated_at: datetime

from src.core.enums import RatingActionType
from src.schemas.base import BaseSchema


class ResponseRatingSchema(BaseSchema):
    """Схема для ответа на оценку фильма."""

    action: RatingActionType

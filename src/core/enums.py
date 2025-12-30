from enum import Enum


class RatingActionType(str, Enum):
    """Варианты взаимодействия с рейтингом."""

    CREATED = "created"
    UPDATED = "updated"
    DELETED = "deleted"

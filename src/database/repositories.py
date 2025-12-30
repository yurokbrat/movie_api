from litestar.contrib.sqlalchemy import repository

from src.database.models import Movie, Genre, Rating


class MovieRepository(repository.SQLAlchemyAsyncRepository[Movie]):
    """Movie repository."""

    model_type = Movie


class GenreRepository(repository.SQLAlchemyAsyncRepository[Genre]):
    """Genre repository."""

    model_type = Genre


class RatingRepository(repository.SQLAlchemyAsyncRepository[Rating]):
    """Rating repository."""

    model_type = Rating

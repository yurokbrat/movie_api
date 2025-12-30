from uuid import UUID

from litestar import Controller
from litestar.exceptions import NotFoundException

from src.database.models import Movie
from src.database.repositories import MovieRepository


class BaseController(Controller):
    """Базовый контроллер."""

    async def _get_movie_or_404(
        self,
        *,
        movie_repo: MovieRepository,
        movie_id: UUID,
    ) -> Movie:
        """Получить фильм или вернуть 404."""
        movie = await movie_repo.get_one_or_none(id=movie_id)
        if not movie:
            raise NotFoundException(
                detail=f"Фильм с ID '{movie_id}' не существует.",
            )
        return movie

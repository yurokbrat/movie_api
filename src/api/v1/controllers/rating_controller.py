from uuid import UUID

from litestar import Request, Response, status_codes
from litestar.di import Provide
from litestar.handlers.http_handlers import decorators

from src.api.v1.controllers.base_controller import BaseController
from src.api.v1.guards import is_verified
from src.api.v1.params import MOVIE_ID_PARAM, RATING_PARAM
from src.core.dependncies.providers import provide_movie_repo, provide_rating_repo
from src.core.enums import RatingActionType
from src.database.repositories import MovieRepository, RatingRepository
from src.schemas.rating import ResponseRatingSchema
from src.services import RatingService


class RatingController(BaseController):
    """Контроллер для оценки фильмов."""

    path = "/movies/{movie_id:uuid}/rate"
    dependencies = {
        "movie_repo": Provide(provide_movie_repo),
        "rating_repo": Provide(provide_rating_repo),
    }
    tags = ["Фильмы"]

    @decorators.post(guards=[is_verified])
    async def rate_movie(
        self,
        request: Request,
        movie_repo: MovieRepository,
        rating_repo: RatingRepository,
        movie_id: UUID = MOVIE_ID_PARAM,
        rating_value: int = RATING_PARAM,
    ) -> Response[ResponseRatingSchema]:
        """Оценить фильм."""
        movie = await self._get_movie_or_404(movie_repo=movie_repo, movie_id=movie_id)
        rating_service = RatingService(movie_repo, rating_repo)
        action = await rating_service.add_or_update_rating(
            movie=movie, rating_value=rating_value, user_id=request.user.id
        )
        status_code = (
            status_codes.HTTP_201_CREATED if action == RatingActionType.CREATED else status_codes.HTTP_200_OK
        )
        return Response(content=ResponseRatingSchema(action=action), status_code=status_code)

    @decorators.delete(guards=[is_verified])
    async def delete_rate_movie(
        self,
        movie_repo: MovieRepository,
        rating_repo: RatingRepository,
        request: Request,
        movie_id: UUID = MOVIE_ID_PARAM,
    ) -> None:
        """Удалить оценку о фильме"""
        movie = await self._get_movie_or_404(movie_repo=movie_repo, movie_id=movie_id)
        rating_service = RatingService(movie_repo, rating_repo)
        await rating_service.delete_rating(movie=movie, user_id=request.user.id)
        return None

from uuid import UUID

from litestar.di import Provide
from litestar.handlers.http_handlers import decorators
from litestar.pagination import OffsetPagination
from litestar.params import Parameter
from litestar.repository.filters import LimitOffset, CollectionFilter
from pydantic import TypeAdapter

from src.api.v1.controllers.base_controller import BaseController
from src.api.v1.params import MOVIE_ID_PARAM
from src.core.dependncies.providers import (
    provide_movie_repo,
    provide_movie_details_repo,
    provide_genre_repo,
)
from src.database.models import Movie
from src.database.repositories import MovieRepository, GenreRepository
from src.schemas import (
    MovieListItemSchema,
    MovieDetailSchema,
    UpdateMovieSchema,
    CreateMovieSchema,
)


class MovieController(BaseController):
    """Контроллер для фильмов."""

    path = "/movies"
    dependencies = {
        "movie_repo": Provide(provide_movie_repo),
        "genre_repo": Provide(provide_genre_repo),
    }
    tags = ["Фильмы"]

    @decorators.get()
    async def get_list_movies(
        self,
        movie_repo: MovieRepository,
        limit_offset: LimitOffset,
    ) -> OffsetPagination[MovieListItemSchema]:
        """Получить список фильмов с пагинацией."""
        result, count = await movie_repo.list_and_count(limit_offset)
        adapter = TypeAdapter(list[MovieListItemSchema])
        return OffsetPagination(
            items=adapter.validate_python(result),
            total=count,
            limit=limit_offset.limit,
            offset=limit_offset.offset,
        )

    @decorators.get(
        "/{movie_id:uuid}", dependencies={"movie_repo": provide_movie_details_repo}
    )
    async def get_detail_movie(
        self,
        movie_repo: MovieRepository,
        movie_id: UUID = MOVIE_ID_PARAM,
    ) -> MovieDetailSchema:
        """Получить фильм по ID."""
        movie = await self._get_movie_or_404(movie_repo=movie_repo, movie_id=movie_id)
        return MovieDetailSchema.model_validate(movie)

    @decorators.post()
    async def create_movie(
        self,
        movie_repo: MovieRepository,
        genre_repo: GenreRepository,
        data: CreateMovieSchema,
    ) -> MovieDetailSchema:
        """Создать фильм."""
        validated_data = data.model_dump(exclude_unset=True, exclude_none=True)
        genre_ids = validated_data.pop("genres", [])
        movie = Movie(**validated_data)
        if genre_ids:
            id_filter = CollectionFilter(field_name="id", values=genre_ids)
            found_genres = await genre_repo.list(id_filter)
            movie.genres = found_genres
        await movie_repo.add(data=movie)
        await movie_repo.session.commit()
        await movie_repo.session.refresh(movie, ["genres"])
        return MovieDetailSchema.model_validate(movie)

    @decorators.patch(
        "/{movie_id:uuid}", dependencies={"movie_repo": provide_movie_details_repo}
    )
    async def update_movie(
        self,
        movie_repo: MovieRepository,
        data: UpdateMovieSchema,
        movie_id: UUID = MOVIE_ID_PARAM,
    ) -> UpdateMovieSchema:
        """Обновить фильм"""
        movie = await self._get_movie_or_404(movie_repo=movie_repo, movie_id=movie_id)
        raw_obj = data.model_dump(exclude_unset=True, exclude_none=True)
        await movie.update_fields(repo=movie_repo, **raw_obj)
        return UpdateMovieSchema.model_validate(movie)

    @decorators.delete("/{movie_id:uuid}")
    async def delete_movie(
        self,
        movie_repo: MovieRepository,
        movie_id: UUID = MOVIE_ID_PARAM,
    ) -> None:
        """Удалить фильм"""
        movie = await self._get_movie_or_404(movie_repo=movie_repo, movie_id=movie_id)
        await movie_repo.delete(movie.id)
        await movie_repo.session.commit()
        return None

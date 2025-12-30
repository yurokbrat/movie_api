from uuid import UUID

from litestar.exceptions import NotFoundException
from litestar.params import Parameter, Dependency
from litestar.repository import filters
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from src.database.models import Movie
from src.database.repositories import MovieRepository, GenreRepository, RatingRepository


async def provide_movie_repo(db_session: AsyncSession) -> MovieRepository:
    """This provides the default Movie repository."""
    return MovieRepository(session=db_session)


async def get_movie(
    movie_id: UUID,
    movie_repo: MovieRepository = Dependency(),
) -> Movie:
    """DI для получения фильма с проверкой существования."""
    movie = await movie_repo.get_one_or_none(id=movie_id)
    if not movie:
        raise NotFoundException(
            detail=f"Фильм с ID '{movie_id}' не существует.",
        )
    return movie


async def provide_limit_offset_pagination(
    current_page: int = Parameter(ge=1, query="currentPage", default=1, required=False),
    page_size: int = Parameter(
        query="pageSize",
        ge=1,
        default=10,
        required=False,
    ),
) -> filters.LimitOffset:
    """Add offset/limit pagination.

    Return type consumed by `Repository.apply_limit_offset_pagination()`.

    Parameters
    ----------
    current_page : int
        LIMIT to apply to select.
    page_size : int
        OFFSET to apply to select.
    """
    return filters.LimitOffset(page_size, page_size * (current_page - 1))


async def provide_movie_details_repo(db_session: AsyncSession) -> MovieRepository:
    return MovieRepository(
        statement=select(Movie).options(selectinload(Movie.genres)),
        session=db_session,
    )


async def provide_genre_repo(db_session: AsyncSession) -> GenreRepository:
    """This provides the default Genre repository."""
    return GenreRepository(session=db_session)


async def provide_rating_repo(db_session: AsyncSession) -> RatingRepository:
    """Provide Rating Repository."""
    return RatingRepository(session=db_session)

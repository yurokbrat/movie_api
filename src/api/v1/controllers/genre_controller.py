from uuid import UUID

from advanced_alchemy.service import OffsetPagination
from litestar import Controller, get, post, patch, delete
from litestar.handlers.http_handlers import decorators
from litestar.di import Provide
from litestar.exceptions import HTTPException, NotFoundException
from litestar.params import Parameter
from litestar.repository.filters import LimitOffset
from litestar.status_codes import HTTP_409_CONFLICT
from pydantic import TypeAdapter

from src.api.v1.guards import is_verified
from src.core.dependncies.providers import provide_genre_repo
from src.database.models import Genre
from src.database.repositories import GenreRepository
from src.schemas.genre import (
    ReadGenreSchema,
    CreateGenreSchema,
    UpdateGenreSchema,
    DetailReadGenreSchema,
)


class GenreController(Controller):
    """Контроллер для жанров"""

    path = "/genres"
    dependencies = {"genre_repo": Provide(provide_genre_repo)}
    tags = ["Жанры"]

    @decorators.get()
    async def get_list_genres(
        self,
        genre_repo: GenreRepository,
        limit_offset: LimitOffset,
    ) -> OffsetPagination[ReadGenreSchema]:
        """Получить список жанров с пагинацией"""
        results, count = await genre_repo.list_and_count(limit_offset)
        adapter = TypeAdapter(list[ReadGenreSchema])
        return OffsetPagination(
            items=adapter.validate_python(results),
            total=count,
            limit=limit_offset.limit,
            offset=limit_offset.offset,
        )

    @decorators.get("/{genre_id:uuid}")
    async def get_detail_genre(
        self,
        genre_repo: GenreRepository,
        genre_id: UUID = Parameter(
            title="ID жанра",
            description="Жанр, который нужно обновить.",
        ),
    ) -> DetailReadGenreSchema:
        """Получить жанр по ID"""
        genre = await genre_repo.get_one_or_none(id=genre_id)
        if not genre:
            raise NotFoundException(
                detail=f"Жанр с ID '{genre_id}' не существует.",
            )
        return DetailReadGenreSchema.model_validate(genre)

    @decorators.post(guards=[is_verified])
    async def create_genre(
        self,
        genre_repo: GenreRepository,
        data: CreateGenreSchema,
    ) -> ReadGenreSchema:
        """Создать новый жанр."""
        if existing := await genre_repo.get_one_or_none(name=data.name):
            raise HTTPException(
                status_code=HTTP_409_CONFLICT,
                detail=f"Жанр '{data.name}' уже существует.",
                extra={"existing_id": str(existing.id)},
            )
        validated_data = data.model_dump(exclude_unset=True, exclude_none=True)
        genre = await genre_repo.add(Genre(**validated_data))
        await genre_repo.session.commit()
        return ReadGenreSchema.model_validate(genre)

    @decorators.patch("/{genre_id:uuid}")
    async def update_genre(
        self,
        genre_repo: GenreRepository,
        data: UpdateGenreSchema,
        genre_id: UUID = Parameter(
            title="ID жанра",
            description="Жанр, который нужно обновить.",
        ),
    ) -> UpdateGenreSchema:
        """Обновить жанр."""
        genre: Genre = await genre_repo.get_one_or_none(id=genre_id)
        if not genre:
            raise NotFoundException(
                detail=f"Жанр с ID '{genre_id}' не существует.",
            )
        raw_obj = data.model_dump(exclude_unset=True, exclude_none=True)
        await genre.update_fields(repo=genre_repo, **raw_obj)
        return UpdateGenreSchema.model_validate(genre)

    @decorators.delete("/{genre_id:uuid}")
    async def delete_genre(
        self,
        genre_repo: GenreRepository,
        genre_id: UUID = Parameter(
            title="ID жанра",
            description="Жанр, который нужно удалить.",
        ),
    ) -> None:
        """Удалить жанр."""
        await genre_repo.delete(genre_id)
        await genre_repo.session.commit()
        return None

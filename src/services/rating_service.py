from decimal import Decimal, ROUND_HALF_UP
from uuid import UUID

from litestar.exceptions import NotFoundException

from src.core.enums import RatingActionType
from src.database.models import Rating, Movie
from src.database.repositories import MovieRepository, RatingRepository


class RatingService:
    """Сервис для работы с рейтингом фильма."""

    def __init__(
        self, movie_repo: MovieRepository, rating_repo: RatingRepository
    ) -> None:
        self.movie_repo = movie_repo
        self.rating_repo = rating_repo

    async def add_or_update_rating(
        self, movie: Movie, rating_value: int, user_id: UUID
    ) -> RatingActionType:
        rating = await self.rating_repo.get_one_or_none(
            movie_id=movie.id, user_id=user_id
        )
        old_rating = 0
        if rating:
            old_rating = rating.rating
            await rating.update_fields(repo=self.rating_repo, rating=rating_value)
            action = RatingActionType.UPDATED
        else:
            rating = Rating(
                movie_id=movie.id,
                user_id=user_id,
                rating=rating_value,
            )
            await self.rating_repo.add(rating)
            action = RatingActionType.CREATED
        await self.recalculate_movie_rating(
            movie=movie,
            new_rating=rating_value,
            old_rating=old_rating,
            action=action,
        )
        await self.rating_repo.session.commit()
        return action

    async def delete_rating(self, movie: Movie, user_id: UUID) -> None:
        """Удалить оценку на фильм."""
        rating = await self.rating_repo.get_one_or_none(
            movie_id=movie.id, user_id=user_id
        )
        if not rating:
            raise NotFoundException(
                detail=f"Пользователь не оставлял оценку на указанный фильм."
            )

        old_rating = rating.rating
        action = RatingActionType.DELETED
        await self.rating_repo.delete(rating.id)
        await self.recalculate_movie_rating(
            movie=movie,
            old_rating=old_rating,
            action=action,
        )
        await self.rating_repo.session.commit()

    @staticmethod
    async def recalculate_movie_rating(
        *,
        movie: Movie,
        old_rating: int,
        action: RatingActionType,
        new_rating: int | None = None,
    ) -> None:
        """Пересчитать рейтинг фильма после изменения оценки."""
        match action:
            case RatingActionType.CREATED:
                rating_sum = movie.rating_sum + new_rating
                total_ratings = movie.total_ratings + 1
            case RatingActionType.UPDATED:
                rating_sum = max(movie.rating_sum - old_rating + new_rating, 0)
                total_ratings = movie.total_ratings
            case RatingActionType.DELETED:
                rating_sum = movie.rating_sum - old_rating
                total_ratings = movie.total_ratings - 1
            case _:
                rating_sum = movie.rating_sum
                total_ratings = movie.total_ratings

        average = rating_sum / total_ratings if total_ratings > 0 else 0.0
        average_rating = float(
            Decimal(average).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
        )

        await movie.update_fields(
            should_commit=False,
            rating_sum=rating_sum,
            total_ratings=total_ratings,
            average_rating=average_rating,
        )

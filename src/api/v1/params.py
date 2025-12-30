from litestar.params import Parameter

MOVIE_ID_PARAM = Parameter(
    title="ID фильма",
    description="Фильм, который оценивают.",
)

RATING_PARAM = Parameter(
    title="Оценка",
    description="Оценка, которую нужно оставить.",
    le=5,
    gt=0,
)

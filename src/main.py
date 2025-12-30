from litestar import Litestar
from litestar.di import Provide

from src.api.v1.controllers import GenreController, MovieController
from src.api.v1.controllers.rating_controller import RatingController
from src.core.config.settings import settings
from src.core.dependncies.providers import provide_limit_offset_pagination
from src.database.config import sqlalchemy_plugin
from src.core.config.plugins import litestar_user_plugin


app = Litestar(
    route_handlers=[MovieController, GenreController, RatingController],
    plugins=[sqlalchemy_plugin, litestar_user_plugin],
    debug=settings.IS_DEBUG,
    dependencies={"limit_offset": Provide(provide_limit_offset_pagination)},
)

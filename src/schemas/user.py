from dataclasses import dataclass

from litestar.contrib.sqlalchemy.dto import SQLAlchemyDTO, SQLAlchemyDTOConfig
from litestar.dto import DataclassDTO

from src.database.models.user import User


@dataclass
class UserRegistrationDTOInput:
    email: str
    password: str


class UserRegistrationDTO(DataclassDTO[UserRegistrationDTOInput]):
    pass


class UserReadDTO(SQLAlchemyDTO[User]):
    config = SQLAlchemyDTOConfig(exclude={"password_hash"}, max_nested_depth=0)


class UserUpdateDTO(SQLAlchemyDTO[User]):
    config = SQLAlchemyDTOConfig(
        exclude={
            "password_hash",
            "ratings",
            "id",
            "is_active",
            "is_verified",
            "created_at",
            "updated_at",
        },
        partial=True,
    )

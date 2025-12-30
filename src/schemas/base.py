from pydantic import ConfigDict, BaseModel


class BaseSchema(BaseModel):
    """Base model for schemas."""

    model_config = ConfigDict(
        from_attributes=True,
    )

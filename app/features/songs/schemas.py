from pydantic import BaseModel, Field


class SongsCreate(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    description: str | None = None
    price_cents: int = Field(ge=0)


class SongsRead(BaseModel):
    id: int
    name: str
    genre: str
    length: int

    class Config:
        from_attributes = True

from sqlalchemy.exc import IntegrityError
from .repository import SongsRepository
from app.core.errors import NotFoundError, ConflictError, ValidationError
from .schemas import SongsCreate
from .models import Songs


class SongsService:
    """Business rules & orchestration (no SQL here)."""

    def __init__(self, repo: SongsRepository):
        self.repo = repo

    def create_Songs(self, payload: SongsCreate) -> Songs:
        # Example domain rule: enforce unique name with friendly error
        try:
            return self.repo.create(
                name=payload.name,
                description=payload.description,
                price_cents=payload.price_cents,
            )
        except IntegrityError:
            raise ConflictError("Songs name must be unique")

    def get_Songs(self, Songs_id: int) -> Songs:
        obj = self.repo.get(Songs_id)
        if not obj:
            raise NotFoundError("Songs not found")
        return obj

    def list_Songs(self, *, q: str | None, limit: int, offset: int):
        return self.repo.list(q=q, limit=limit, offset=offset)

    def update_Songs(self, Songs_id: int, payload: SongsCreate) -> Songs:
        try:
            obj = self.repo.update(
                Songs_id,
                name=payload.name,
                description=payload.description,
                price_cents=payload.price_cents,
            )
        except IntegrityError:
            raise ConflictError("Songs name must be unique")
        if not obj:
            raise NotFoundError("Songs not found")
        return obj

    def delete_Songs(self, Songs_id: int) -> None:
        ok = self.repo.delete(Songs_id)
        if not ok:
            raise NotFoundError("Songs not found")

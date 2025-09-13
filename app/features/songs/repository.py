from typing import Sequence
from sqlalchemy import Select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from .models import Songs


class SongsRepository:
    """
    All DB access lives here
    """

    def __init__(self, db: Session):
        self.db = db

    def create(self, *, name: str, description: str | None, price_cents: int) -> Songs:
        obj = Songs(name=name, description=description, price_cents=price_cents)
        self.db.add(obj)

        try:
            self.db.commit()
        except IntegrityError:
            self.db.rollback()
            raise

        self.db.refresh(obj)
        return obj

    def get(self, Songs_id: int) -> Songs | None:
        return self.db.get(Songs, Songs_id)

    def get_by_name(self, Songs_name: str) -> Songs | None:
        stmt = Select(Songs).where(Songs.name == Songs_name).limit(1)
        return self.db.execute(stmt).scalars().first()

    def list(
        self, *, q: str | None = None, limit: int = 20, offset: int = 0
    ) -> Sequence[Songs]:
        stmt = Select(Songs).order_by(Songs.id.desc())
        if q:
            stmt = stmt.filter(Songs.name.ilike(f"%{q}%"))
        return self.db.execute(stmt.limit(limit).offset(offset)).scalars().all()

    def update(
        self, Songs_id: int, *, name: str, description: str | None, price_cents: int
    ) -> Songs | None:
        obj = self.get(Songs_id)
        if not obj:
            return None
        obj.name = name
        obj.description = description
        obj.price_cents= price_cents
        try:
            self.db.commit()
        except IntegrityError:
            self.db.rollback()
            raise
        self.db.refresh(obj)
        return obj

    def delete(self, Songs_id: int) -> bool:
        obj = self.get(Songs_id)
        if not obj:
            return False
        self.db.delete(obj)
        self.db.commit()
        return True

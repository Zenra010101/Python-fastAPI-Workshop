from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.core.errors import NotFoundError, ConflictError, ValidationError
from .schemas import SongsCreate, SongsRead
from .repository import SongsRepository
from .services import SongsService

router = APIRouter(prefix="/Songs", tags=["Songs"])


def get_service(db: Session = Depends(get_db)) -> SongsService:
    return SongsService(SongsRepository(db))


@router.post("/", response_model=SongsRead, status_code=201)
def create_Songs(payload: SongsCreate, svc: SongsService = Depends(get_service)):
    try:
        return svc.create_Songs(payload)
    except ConflictError as e:
        raise HTTPException(status_code=409, detail=str(e))


@router.get("/{Songs_id}", response_model=SongsRead)
def get_Songs(Songs_id: int, svc: SongsService = Depends(get_service)):
    try:
        return svc.get_Songs(Songs_id)
    except NotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/", response_model=list[SongsRead])
def list_Songs(
    q: str | None = None,
    limit: int = 20,
    offset: int = 0,
    svc: SongsService = Depends(get_service),
):
    return svc.list_Songs(q=q, limit=limit, offset=offset)


@router.put("/{Songs_id}", response_model=SongsRead)
def update_Songs(
    Songs_id: int, payload: SongsCreate, svc: SongsService = Depends(get_service)
):
    try:
        return svc.update_Songs(Songs_id, payload)
    except NotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ConflictError as e:
        raise HTTPException(status_code=409, detail=str(e))


@router.delete("/{Songs_id}", status_code=204)
def delete_Songs(Songs_id: int, svc: SongsService = Depends(get_service)):
    try:
        svc.delete_Songs(Songs_id)
    except NotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))

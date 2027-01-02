from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from api.database import session_connect
from api.models.homes import Home
from api.models.users import User
from api.schemas.users import UserCreate, UserResponse

router = APIRouter(prefix="/users", tags=["users"])


@router.post("", status_code=201, response_model=UserResponse)
def create_user(data: UserCreate, db: Session = Depends(session_connect)):
    home = db.get(Home, data.home_id)
    if home is None:
        raise HTTPException(status_code=404, detail="Hogar no encontrado")
    if data.telegram_id is not None:
        query = select(User).where(User.telegram_id == data.telegram_id)
        existing = db.scalars(query).first()
        if existing is not None:
            raise HTTPException(
                status_code=409, detail="ID de telegram ya fue registrado"
            )
    user = User(**data.model_dump())
    db.add(user)
    db.flush()
    db.refresh(user)
    return user


@router.get("", response_model=list[UserResponse])
def list_users(db: Session = Depends(session_connect)):
    query = select(User).order_by(User.name.asc())
    return db.scalars(query).all()

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from api.database import session_connect
from api.models.categories import Category
from api.schemas.categories import CategoryCreate, CategoryResponse

router = APIRouter(prefix="/categories", tags=["categories"])


@router.post("", status_code=201, response_model=CategoryResponse)
def create_category(data: CategoryCreate, db: Session = Depends(session_connect)):
    query = select(Category).where(
        Category.name == data.name, Category.home_id == data.home_id
    )
    existing = db.scalars(query).first()
    if existing is not None:
        raise HTTPException(status_code=409, detail="La categoria ya existe")
    category = Category(**data.model_dump())
    db.add(category)
    db.flush()
    db.refresh(category)
    return category


@router.get("", response_model=list[CategoryResponse])
def list_categories(db: Session = Depends(session_connect)):
    query = select(Category).order_by(Category.name.asc())
    return db.scalars(query).all()

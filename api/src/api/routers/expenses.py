from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from api.database import session_connect
from api.models.categories import Category
from api.models.expenses import Expense
from api.models.users import User
from api.schemas.expenses import ExpenseCreate, ExpenseResponse

router = APIRouter(prefix="/expenses", tags=["expenses"])


@router.post("", status_code=201, response_model=ExpenseResponse)
def create_expense(data: ExpenseCreate, db: Session = Depends(session_connect)):
    user = db.get(User, data.user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    category = db.get(Category, data.category_id)
    if category is None:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")

    expense = Expense(**data.model_dump())
    db.add(expense)
    db.flush()
    db.refresh(expense)
    return expense


@router.get("", response_model=list[ExpenseResponse])
def list_expenses(db: Session = Depends(session_connect)):
    query = select(Expense).order_by(Expense.expense_date.desc())
    return db.scalars(query).all()

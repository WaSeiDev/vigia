from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from api.database import session_connect
from api.models.categories import Categories
from api.models.expenses import Expenses
from api.models.users import Users
from api.schemas.expenses import ExpenseCreate, ExpenseResponse

app = FastAPI()


@app.get("/health")
async def root():
    return {"message": "Hello World"}


@app.post("/expenses", status_code=201, response_model=ExpenseResponse)
def expense_create(data: ExpenseCreate, db: Session = Depends(session_connect)):
    user = db.get(Users, data.user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    category = db.get(Categories, data.category_id)
    if category is None:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")

    expense = Expenses(**data.model_dump())
    db.add(expense)
    db.flush()
    db.refresh(expense)
    return expense


@app.get("/expenses")
async def list_expenses(db: Session = Depends(session_connect)):
    return {"message": "Otras cosas"}

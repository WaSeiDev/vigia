from fastapi import FastAPI

from api.routers import categories, expenses, users

app = FastAPI()

app.include_router(expenses.router)
app.include_router(categories.router)
app.include_router(users.router)


@app.get("/health")
async def root():
    return {"message": "Hello World"}

from fastapi import FastAPI
from sqlmodel import SQLModel
from db.session import engine
from routers import item

app = FastAPI()
app.include_router(item.router)  # Assuming 'router' is imported from routers/item.py

@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)
from fastapi import FastAPI
from DataBase.db import engine
import DataBase.db_model as db_model
from Routes.get_students import router as crud_router
from Routes.create import router as create_router
from Routes.update import router as update_router
from Routes.delete import router as delete_router

app = FastAPI(title="Student Management System")

db_model.Base.metadata.create_all(bind=engine)

# Include the CRUD routes
app.include_router(crud_router)
app.include_router(create_router)
app.include_router(update_router)
app.include_router(delete_router)


@app.get("/")
def index():
    return {"message": "Welcome to Student Management System API"}
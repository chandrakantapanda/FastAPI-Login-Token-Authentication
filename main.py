# main.py
from fastapi import FastAPI
from database import engine, Base
from auth import router as auth_router

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI JWT Auth Example")

# Include auth routes
app.include_router(auth_router, prefix="/auth", tags=["Auth"])

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI JWT Authentication!"}

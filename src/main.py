from fastapi import FastAPI
from src.routers import user

app = FastAPI(title="User API", version="1.0.0")

app.include_router(user.router)

@app.get("/")
def read_root():
    return {"message": "User API is running"}
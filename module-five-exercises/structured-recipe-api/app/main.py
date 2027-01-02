from fastapi import FastAPI
from app.routers import recipes

app = FastAPI()

app.include_router(
    recipes.router,
    prefix="/recipes",
    tags=["recipes"]
)
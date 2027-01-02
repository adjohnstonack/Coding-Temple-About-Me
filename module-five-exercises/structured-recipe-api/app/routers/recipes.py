from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()


class RecipeCreate(BaseModel):
    title: str
    cuisine: str
    servings: int
    ingredients: list[str] = []


recipes: list[dict] = [
    {"id": 1, "title": "Pasta Carbonara", "cuisine": "Italian", "servings": 2},
    {"id": 2, "title": "Tacos al Pastor", "cuisine": "Mexican", "servings": 4},
]

_next_id = 3


@router.get("/")
def list_recipes():
    return recipes


@router.get("/{recipe_id}")
def get_recipe(recipe_id: int):
    for recipe in recipes:
        if recipe["id"] == recipe_id:
            return recipe

    raise HTTPException(status_code=404, detail="Recipe not found")


@router.post("/", status_code=201)
def create_recipe(recipe: RecipeCreate):
    global _next_id

    new_recipe = recipe.model_dump()
    new_recipe["id"] = _next_id

    recipes.append(new_recipe)
    _next_id += 1

    return new_recipe
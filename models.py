from pydantic import BaseModel

class Step(BaseModel):
    order: int
    instruction: str
    duration_minutes: int | None = None
    temp: str | None = None
    tips: str | None = None

class Ingredient(BaseModel):
    name: str
    amount: float
    unit: str

class MealRequest(BaseModel):
    ingredients: list[str]
    servings: int
    cuisine_type: str | None = None
    cooking_style: str | None = None
    exclusions: list[str] | None = None
    equipment: list[str] | None = None

class Recipe(BaseModel):
    name: str
    cuisine_type: str
    cooking_style: str
    prep_time_minutes: int
    cook_time_minutes: int
    servings: int
    ingredients: list[Ingredient]
    equipment_needed: list[str] | None = None
    steps: list[Step]
    notes: str | None = None            
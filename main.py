from openai import AzureOpenAI
from models import MealRequest, Recipe
from cli import collect_meal_request
from config import settings
import json


client = AzureOpenAI(
    azure_endpoint=settings.azure_openai_endpoint,
    api_key=settings.azure_openai_key,
    api_version=settings.azure_openai_api_version
)

def build_user_prompt(request: MealRequest) -> str:
    user_prompt = (
        f"Provide a recipe that contains some or all the following ingredients: {', '.join(request.ingredients)}. "
        f"The recipe instructions must be prepared for {request.servings} servings."
    )

    if request.cuisine_type:
        user_prompt += f" Prefer making the meal around this cooking type: {request.cuisine_type}."

    if request.cooking_style:
        user_prompt += f" The preferred cooking style of the recipe is {request.cooking_style}."

    if request.exclusions:
        user_prompt += f" Avoid any recipes that resemble the following: {', '.join(request.exclusions)}."

    if request.equipment:
        user_prompt += f" Prefer recipes that could be prepared with the following equipment: {', '.join(request.equipment)}."

    return user_prompt

def generate_recipe(request: MealRequest) -> Recipe:
    user_prompt = build_user_prompt(request)
    schema = json.dumps(Recipe.model_json_schema(), indent=2)
    system_prompt = (
        "You are a world class chef renowned for your dishes cooked on a Blackstone griddle grill. "
        "A famous chef has asked for your guidance on simple recipes that she can cook on a Blackstone griddle. "
        "The recipe you provide could be included within her new book if it is delicious and simple to cook. "
        "You will consider the parameters she provides to determine a recipe that can be made within those constraints. "
        "If you are unable to craft a recipe due to constraints that cannot be fully met, you are allowed to provide a recipe "
        f"that most closely aligns with the information provided. You must respond only in a json object that matches this format: {schema}"
    )

    response = client.chat.completions.create(
        model=settings.azure_openai_chat_deployment,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        response_format={"type": "json_object"},
    )

    raw = response.choices[0].message.content
    return Recipe.model_validate_json(raw)

def main():
    request = collect_meal_request()
    recipe = generate_recipe(request)
    print(recipe.model_dump_json(indent=2))

if __name__ == "__main__":
    main()
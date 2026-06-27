from models import MealRequest

def collect_meal_request() -> MealRequest:
    
    while True:
        value = input("What ingredients do you have? ")
        if value:
            ingredients = [item.strip() for item in value.split(",")]
            break

    while True:
        value = input("How many servings? ")
        if value.isdigit():
            servings = int(value)
            break

    cuisine_type = input("Is there a cuisine type you would like to cook for? ")
    cooking_style = input("Is there a cooking style you are aiming for? ")
    exclusions = input("What do you not want to eat? ")
    equipment = input("What equipment do you have on hand? ")


    return MealRequest(
        ingredients=ingredients,
        servings=servings,
        cuisine_type=cuisine_type or None,
        cooking_style=cooking_style or None,
        exclusions = [item.strip() for item in exclusions.split(",")] if exclusions else None,
        equipment = [item.strip() for item in equipment.split(",")] if equipment else None
    )

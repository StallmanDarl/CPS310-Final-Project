
"""CPS 310 Recipe & Meal Planner application."""

from recipe_utils import (
    assign_recipe_to_day,
    create_weekly_meal_plan,
    filter_by_category,
    generate_grocery_list,
    load_config,
    load_recipes,
    search_by_ingredient,
    search_by_name,
)


def display_recipe(recipe):
    """Display one recipe in a readable format."""
    print(f"\n{recipe['name']}")
    print("-" * len(recipe["name"]))
    print(f"Category: {recipe['category']}")
    print(f"Servings: {recipe['servings']}")
    print(f"Prep time: {recipe['prep_time']} minutes")
    print(f"Cook time: {recipe['cook_time']} minutes")
    print("Ingredients:")

    for ingredient in recipe["ingredients"]:
        print(
            f"- {ingredient['quantity']} "
            f"{ingredient['unit']} "
            f"{ingredient['name']}"
        )


def list_recipes(recipes):
    """Display a numbered list of recipe names."""
    if not recipes:
        print("\nNo recipes found.")
        return

    print("\nRecipes")
    print("-------")

    for index, recipe in enumerate(recipes, start=1):
        print(f"{index}. {recipe['name']} ({recipe['category']})")


def choose_recipe(recipes):
    """Prompt the user to select and view a recipe."""
    list_recipes(recipes)

    if not recipes:
        return

    try:
        selection = int(input("\nEnter recipe number: ").strip())
    except ValueError:
        print("Invalid selection. Please enter a number.")
        return

    if selection < 1 or selection > len(recipes):
        print("Invalid selection. Please choose an available recipe.")
        return

    display_recipe(recipes[selection - 1])


def display_meal_plan(meal_plan):
    """Display all seven days of the weekly meal plan."""
    print("\n7-Day Meal Plan")
    print("---------------")

    for day, recipe in meal_plan.items():
        if recipe is None:
            print(f"{day}: No meal assigned")
        else:
            print(f"{day}: {recipe['name']}")


def build_weekly_meal_plan(meal_plan, recipes):
    """Allow the user to assign recipes to days of the week."""
    display_meal_plan(meal_plan)

    while True:
        day = input(
            "\nEnter a day to assign a recipe "
            "(or type 'done' to return): "
        ).strip()

        if day.casefold() == "done":
            break

        try:
            # Validate the weekday before asking for a recipe.
            if day.casefold() not in [
                existing_day.casefold() for existing_day in meal_plan
            ]:
                raise ValueError("Invalid day of the week.")

        except ValueError:
            print("Invalid day. Please enter a valid weekday.")
            continue

        if not recipes:
            print("No recipes are available.")
            continue

        list_recipes(recipes)

        try:
            selection = int(input("Enter recipe number: ").strip())
        except ValueError:
            print("Invalid selection. Please enter a number.")
            continue

        if selection < 1 or selection > len(recipes):
            print("Invalid selection. Please choose an available recipe.")
            continue

        try:
            assign_recipe_to_day(
                meal_plan,
                day,
                recipes[selection - 1],
            )
        except ValueError as error:
            print(error)
            continue

        print(f"{day.title()} updated successfully.")

    display_meal_plan(meal_plan)


def display_grocery_list(meal_plan):
    """Display the grocery list generated from the meal plan."""
    try:
        grocery_list = generate_grocery_list(meal_plan)
    except ValueError as error:
        print(f"Unable to generate grocery list: {error}")
        return

    print("\nGrocery List")
    print("------------")

    if not grocery_list:
        print("No ingredients found. Add meals to your weekly plan first.")
        return

    for item in grocery_list:
        quantity = f"{item['quantity']:g}"
        unit = f" {item['unit']}" if item["unit"] else ""

        print(f"- {quantity}{unit} {item['name']}")


def main():
    """Run the Recipe & Meal Planner application."""
    config = load_config("config.json")
    recipes = load_recipes(config["recipe_file"])
    meal_plan = create_weekly_meal_plan()

    while True:
        print(f"\n{config['app_title']}")
        print("=" * len(config["app_title"]))
        print("1. List all recipes")
        print("2. Search recipes by name")
        print("3. Search recipes by ingredient")
        print("4. Filter recipes by category")
        print("5. View recipe details")
        print("6. Build a 7-day meal plan")
        print("7. Generate grocery list")
        print("8. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            list_recipes(recipes)

        elif choice == "2":
            term = input("Enter recipe name: ").strip()
            results = search_by_name(recipes, term)
            list_recipes(results)

        elif choice == "3":
            ingredient = input("Enter an ingredient: ").strip()
            results = search_by_ingredient(recipes, ingredient)
            list_recipes(results)

        elif choice == "4":
            category = input("Enter category: ").strip()
            results = filter_by_category(recipes, category)
            list_recipes(results)

        elif choice == "5":
            choose_recipe(recipes)

        elif choice == "6":
            build_weekly_meal_plan(meal_plan, recipes)

        elif choice == "7":
            display_grocery_list(meal_plan)

        elif choice == "8":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose a number from 1 to 8.")


if __name__ == "__main__":
    main()

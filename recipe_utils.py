
"""Utility functions for the Recipe & Meal Planner."""

import json
import math


DAYS_OF_WEEK = (
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
)


def load_config(filename):
    """Load application configuration from a JSON file."""
    with open(filename, encoding="utf-8") as file:
        return json.load(file)


def load_recipes(filename):
    """Load recipe data from a JSON file."""
    with open(filename, encoding="utf-8") as file:
        return json.load(file)


def search_by_name(recipes, search_term):
    """Return recipes whose names contain the search term."""
    search_term = search_term.strip().casefold()

    if not search_term:
        return []

    return [
        recipe
        for recipe in recipes
        if search_term in recipe.get("name", "").casefold()
    ]


def filter_by_category(recipes, category):
    """Return recipes that match the requested category."""
    category = category.strip().casefold()

    if not category:
        return []

    return [
        recipe
        for recipe in recipes
        if recipe.get("category", "").casefold() == category
    ]


def search_by_ingredient(recipes, ingredient_name):
    """Return recipes containing an ingredient matching the search term."""
    ingredient_name = ingredient_name.strip().casefold()

    if not ingredient_name:
        return []

    matching_recipes = []

    for recipe in recipes:
        for ingredient in recipe.get("ingredients", []):
            name = ingredient.get("name", "")

            if ingredient_name in name.casefold():
                matching_recipes.append(recipe)
                break

    return matching_recipes


def create_weekly_meal_plan():
    """Create an empty meal plan containing all seven days."""
    return {day: None for day in DAYS_OF_WEEK}


def assign_recipe_to_day(meal_plan, day, recipe):
    """Assign a recipe to a specific day of the week."""
    if not isinstance(day, str):
        raise ValueError("Day must be a valid weekday.")

    matching_day = next(
        (
            existing_day
            for existing_day in meal_plan
            if isinstance(existing_day, str)
            and existing_day.casefold() == day.strip().casefold()
        ),
        None,
    )

    if matching_day is None:
        raise ValueError("Invalid day of the week.")

    meal_plan[matching_day] = recipe


def generate_grocery_list(meal_plan):
    """Combine matching ingredients from all assigned meals."""
    grocery_items = {}

    for recipe in meal_plan.values():
        if recipe is None:
            continue

        for ingredient in recipe.get("ingredients", []):
            if not isinstance(ingredient, dict):
                raise ValueError("Each ingredient must be a dictionary.")

            name = ingredient.get("name", "")
            unit = ingredient.get("unit", "")
            quantity = ingredient.get("quantity")

            if not isinstance(name, str) or not name.strip():
                raise ValueError("Ingredient name cannot be empty.")

            if not isinstance(unit, str):
                raise ValueError("Ingredient unit must be text.")

            if (
                isinstance(quantity, bool)
                or not isinstance(quantity, (int, float))
                or not math.isfinite(quantity)
            ):
                raise ValueError("Ingredient quantity must be a finite number.")

            name = name.strip()
            unit = unit.strip()

            # Combine ingredients with matching names and units.
            key = (name.casefold(), unit.casefold())

            if key not in grocery_items:
                grocery_items[key] = {
                    "name": name,
                    "quantity": 0,
                    "unit": unit,
                }

            grocery_items[key]["quantity"] += quantity

    return sorted(
        grocery_items.values(),
        key=lambda item: (item["name"].casefold(), item["unit"].casefold()),
    )

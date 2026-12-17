"""Utility functions for the Recipe & Meal Planner."""

import json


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
    search_term = search_term.lower()
    return [
        recipe
        for recipe in recipes
        if search_term in recipe["name"].lower()
    ]


def filter_by_category(recipes, category):
    """Return recipes that match the requested category."""
    category = category.lower()
    return [
        recipe
        for recipe in recipes
        if recipe["category"].lower() == category
    ]


def search_by_ingredient(recipes, search_term):
    """Return recipes containing the requested ingredient."""
    search_term = search_term.strip().lower()

    if not search_term:
        return []

    return [
        recipe
        for recipe in recipes
        if any(
            search_term in ingredient["name"].lower()
            for ingredient in recipe["ingredients"]
        )
    ]


def random_meal_suggestion(recipes):
    """Return a random recipe or None if empty."""
    import random
    return random.choice(recipes) if recipes else None


def scale_recipe(recipe, new_servings):
    """Return a recipe scaled to the requested servings."""
    from copy import deepcopy

    if type(new_servings) is not int or new_servings <= 0:
        raise ValueError("Servings must be a positive integer.")

    original_servings = recipe["servings"]

    if original_servings <= 0:
        raise ValueError("Original servings must be positive.")

    scaled = deepcopy(recipe)
    factor = new_servings / original_servings

    scaled["servings"] = new_servings

    for ingredient in scaled["ingredients"]:
        ingredient["quantity"] *= factor

    return scaled

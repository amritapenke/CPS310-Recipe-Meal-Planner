"""Tests for the starter Recipe & Meal Planner."""

import json

from recipe_utils import filter_by_category, load_config, load_recipes, search_by_name


def test_search_by_name_finds_partial_match():
    recipes = [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Berry Smoothie", "category": "Snack"},
    ]
    result = search_by_name(recipes, "chicken")
    assert result == [{"name": "Chicken Alfredo", "category": "Dinner"}]


def test_search_by_name_is_case_insensitive():
    recipes = [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Berry Smoothie", "category": "Snack"},
    ]
    result = search_by_name(recipes, "SMOOTHIE")
    assert result == [{"name": "Berry Smoothie", "category": "Snack"}]


def test_search_by_name_returns_empty_list_when_no_match():
    recipes = [{"name": "Chicken Alfredo", "category": "Dinner"}]
    assert search_by_name(recipes, "pizza") == []


def test_filter_by_category_returns_matching_recipes():
    recipes = [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Berry Smoothie", "category": "Snack"},
        {"name": "Tomato Pasta", "category": "Dinner"},
    ]
    result = filter_by_category(recipes, "Dinner")
    assert result == [
        
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Tomato Pasta", "category": "Dinner"},
    ]


def test_filter_by_category_is_case_insensitive():
    recipes = [{"name": "Chicken Alfredo", "category": "Dinner"}]
    assert filter_by_category(recipes, "dinner") == [
        {"name": "Chicken Alfredo", "category": "Dinner"}
    ]


def test_load_config_reads_json(tmp_path):
    config_file = tmp_path / "config.json"
    config_file.write_text(
        json.dumps(
            {
                "app_title": "Test Planner",
                "recipe_file": "recipes.json",
                "default_servings": 2,
            }
        ),
        encoding="utf-8",
    )
    result = load_config(config_file)
    assert result["app_title"] == "Test Planner"
    assert result["default_servings"] == 2


def test_load_recipes_reads_json(tmp_path):
    recipe_file = tmp_path / "recipes.json"
    sample = [
        {
            "name": "Test Recipe",
            "category": "Lunch",
            "servings": 2,
            "prep_time": 5,
            "cook_time": 10,
            "ingredients": [],
        }
    ]
    recipe_file.write_text(json.dumps(sample), encoding="utf-8")
    assert load_recipes(recipe_file) == sample
from recipe_utils import search_by_ingredient


def test_ingredient_search_finds_match():
    recipes = [
        {
            "name": "Chicken Alfredo",
            "ingredients": [{"name": "chicken breast"}]
        },
        {
            "name": "Tomato Pasta",
            "ingredients": [{"name": "tomato"}]
        }
    ]

    result = search_by_ingredient(recipes, "chicken")
    assert result == [recipes[0]]


def test_ingredient_search_case_insensitive():
    recipes = [
        {
            "name": "Chicken Alfredo",
            "ingredients": [{"name": "chicken breast"}]
        }
    ]

    assert search_by_ingredient(recipes, "CHICKEN") == recipes


def test_ingredient_search_no_match():
    recipes = [
        {
            "name": "Tomato Pasta",
            "ingredients": [{"name": "tomato"}]
        }
    ]

    assert search_by_ingredient(recipes, "chicken") == []


def test_ingredient_search_empty_term():
    assert search_by_ingredient([], "") == []

from recipe_utils import random_meal_suggestion


def test_random_meal_returns_available_recipe():
    recipes = [{"name": "Pasta"}, {"name": "Salad"}]
    assert random_meal_suggestion(recipes) in recipes


def test_random_meal_single_recipe():
    recipes = [{"name": "Pasta"}]
    assert random_meal_suggestion(recipes) == recipes[0]


def test_random_meal_empty_collection():
    assert random_meal_suggestion([]) is None


def test_random_meal_does_not_modify_recipes():
    recipes = [{"name": "Pasta"}, {"name": "Salad"}]
    original = recipes.copy()
    random_meal_suggestion(recipes)
    assert recipes == original

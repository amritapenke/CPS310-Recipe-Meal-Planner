import pytest

from recipe_utils import scale_recipe


@pytest.fixture
def sample_recipe():
    return {
        "name": "Pasta",
        "servings": 4,
        "ingredients": [
            {"name": "pasta", "quantity": 12, "unit": "oz"},
            {"name": "cream", "quantity": 2, "unit": "cups"},
        ],
    }


def test_scale_up(sample_recipe):
    result = scale_recipe(sample_recipe, 8)
    assert result["servings"] == 8
    assert result["ingredients"][0]["quantity"] == 24
    assert result["ingredients"][1]["quantity"] == 4


def test_scale_down(sample_recipe):
    result = scale_recipe(sample_recipe, 2)
    assert result["ingredients"][0]["quantity"] == 6
    assert result["ingredients"][1]["quantity"] == 1


def test_same_servings(sample_recipe):
    assert scale_recipe(sample_recipe, 4) == sample_recipe


def test_original_recipe_unchanged(sample_recipe):
    scale_recipe(sample_recipe, 8)
    assert sample_recipe["servings"] == 4
    assert sample_recipe["ingredients"][0]["quantity"] == 12


@pytest.mark.parametrize("servings", [0, -2, 2.5, "four"])
def test_invalid_servings(sample_recipe, servings):
    with pytest.raises(ValueError):
        scale_recipe(sample_recipe, servings)


def test_invalid_original_servings(sample_recipe):
    sample_recipe["servings"] = 0
    with pytest.raises(ValueError):
        scale_recipe(sample_recipe, 4)

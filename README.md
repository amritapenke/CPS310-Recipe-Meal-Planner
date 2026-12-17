# CPS 310 Final Project Starter
## Recipe & Meal Planner

This repository contains the starter code for the CPS 310 final project.

The application currently supports:

- loading recipe data from JSON
- listing all recipes
- searching recipes by name
- filtering recipes by category
- viewing recipe details
- loading basic configuration from `config.json`

This is intentionally a **starter project**, not a finished application.

## Setup

### Windows

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

### macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 app.py
```

## Run Tests

### Windows

```powershell
python -m pytest -v
```

### macOS

```bash
python3 -m pytest -v
```

You are expected to make your own design decisions as you extend the project during the final project.


## Checkpoint 1 Features

- Search by Ingredient: Case-insensitive ingredient search using menu option 6.
- Random Meal Suggestion: Select menu option 7 to receive a random recipe.

## Planned Final Feature

- Scale Recipes by Servings.

## Testing

Run the complete automated test suite with:

    python3 -m pytest -v

## Final Project Features

- Search by Ingredient: Find recipes using available ingredients.
- Random Meal Suggestion: Select a random recipe from the collection.
- Scale Recipes by Servings: Adjust ingredient quantities based on the desired serving count without modifying the original recipe.

## Installation

Requires Python 3.13.

Install dependencies:

    python3 -m pip install -r requirements.txt

## Run the Application

    python3 app.py

Select options 6, 7, or 8 to use the new features.

## Automated Testing

    python3 -m pytest -v

The expanded test suite contains 24 test cases covering
normal behavior, invalid inputs, and edge cases.

## Docker

Build the image:

    docker build -t recipe-meal-planner .

Run the application:

    docker run --rm -it recipe-meal-planner

Run tests inside Docker:

    docker run --rm recipe-meal-planner python -m pytest -q

## Continuous Integration

GitHub Actions automatically checks Python syntax,
runs automated tests, builds the Docker image, runs
containerized tests, and verifies container execution.

## Security and Privacy

The application uses local recipe data and does not
require user accounts. Sensitive configuration files,
virtual environments, and generated caches should
not be committed to the repository.

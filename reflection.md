# CPS 310 — Checkpoint 1 Reflection

Name: Amrita Penke
Global ID: penke1s

## 1. Selected Features

- Recipe Management: Search by Ingredient
- Meal Planning: Random Meal Suggestion
- Grocery/Calculations: Scale Recipes by Servings

The first two features are implemented.
Recipe scaling is planned for the final submission.

## 2. Why I Selected These Features

I selected these features because they improve the
usability of the application. Ingredient search helps
users find recipes based on available ingredients.
Random meal suggestions help users decide what to cook.
Recipe scaling will help users adjust ingredient
quantities based on the required number of servings.

## 3. Most Difficult Feature

Ingredient search was the most challenging feature
so far because it required searching through nested
ingredient data, handling case-insensitive input,
and integrating the functionality into the application.

## 4. GitHub Issues and Planned Work

My planned work is organized around three features:

- Implement ingredient-based recipe search
- Implement random meal suggestion
- Implement recipe scaling by servings

## 5. Branches and Pull Requests

I used feature/ingredient-search and
feature/random-meal for feature development.

Pull request #4 merged ingredient search into main.
Pull request #5 merged random meal suggestion into main.

The random meal commit was initially made on the
ingredient-search branch. I corrected the workflow
by creating the random-meal branch and pushing it
before merging the second pull request.

## 6. Meaningful Commit

Commit 726b7bd:
Implement ingredient search with automated tests.

This commit introduced ingredient-based searching,
integrated it into the application menu, and added
automated tests for the new functionality.

Commit 7aadc5c added random meal suggestion,
additional tests, and README documentation.

## 7. Automated Testing

The original project contained seven automated tests.
I added four ingredient search tests and four random
meal suggestion tests.

The new tests cover matching ingredients,
case-insensitive searches, missing matches,
empty search terms, random recipe selection,
single-recipe collections, empty collections,
and preservation of the original recipe collection.

I ran python3 -m pytest -v.

Final result on main: 15 tests passed.

## 8. Bug or Mistake Discovered

During ingredient search development, pytest
reported an IndentationError in recipe_utils.py.
I corrected the indentation and reran the tests.
All 11 tests passed after the correction.
After implementing the second feature, all 15
tests passed.

## 9. Code Improvements

I would improve input validation and separate
more of the interactive menu logic from the
application's business logic. I would also add
tests for interactive menu behavior.

## 10. Remaining Work

For the final submission, I plan to implement
recipe scaling by servings, validate serving
inputs, add automated tests, improve documentation,
configure Docker and continuous integration,
and review security and privacy practices.

## 11. AI-Assisted Development

I used ChatGPT to assist with feature planning,
Python implementation, automated tests, Git
commands, troubleshooting, and reflection drafting.
I ran the commands and tests in my local VS Code
environment and merged the pull requests on GitHub.

# CPS 310 — Final Project Reflection

Name: Amrita Penke
Global ID: penke1s
Project: Recipe & Meal Planner

## 1. Project Summary

I selected Search by Ingredient, Random Meal Suggestion,
and Scale Recipes by Servings. These features help users
find recipes based on available ingredients, decide what
to cook, and adjust ingredient quantities based on servings.

## 2. Feature Challenge

Recipe scaling was challenging because I needed to adjust
all ingredient quantities without changing the original
recipe. I also needed to handle invalid serving inputs
and integrate the feature into the application menu.

## 3. Git Workflow

The feature/recipe-scaling branch and pull request #6
represent my development process. I separated this work
from main so I could develop and test the feature without
affecting the stable version.

## 4. Commit Quality

Commit 746802c is a good example because it contains
the recipe scaling functionality, input validation,
menu integration, and automated tests. The commit
message clearly explains the purpose of the changes.

## 5. Testing Confidence

The test_original_recipe_unchanged test gives me
confidence because it verifies that scaling a recipe
does not modify the original recipe data.

My test suite increased from 7 original tests to
24 passing tests after implementing all three features.

## 6. Testing Curveball

Passing tests do not guarantee that every possible
user interaction works. During development, all 24
tests passed even though app.py had a syntax error.
This showed me why manually testing the application
is also important.

## 7. Regression

During ingredient search development, pytest exposed
an IndentationError in recipe_utils.py during test
collection. I corrected the indentation and reran
the tests successfully.

I also discovered a menu syntax error while manually
testing recipe scaling and corrected it.

## 8. Docker

Docker provides a consistent Python environment,
including the application files and dependencies.
requirements.txt only specifies Python packages,
while Docker also defines the runtime environment.

Docker verification was configured through GitHub
Actions because the Docker command was unavailable
on my local Mac.

## 9. Docker Curveball

I would first check whether the required dependencies
and application files were included in the image.
I would also check the working directory and Python
version because differences in the environment
could cause the application to fail.

## 10. Continuous Integration

When I push a commit, GitHub Actions starts the
configured workflow. It checks out the repository,
sets up Python, installs dependencies, checks syntax,
and runs pytest.

The workflow also includes Docker build and container
verification steps. Commit 2356b29 produced a successful
GitHub Actions workflow run.

## 11. CI Curveball

A green CI result shows that the configured automated
checks passed for that revision. It does not prove
that the application has no bugs or that every
possible user input has been tested.

## 12. AI-Assisted Development

I used ChatGPT to help implement recipe scaling,
write automated tests, troubleshoot errors, and
configure Docker and GitHub Actions.

I verified the scaling suggestion through pytest
and manually scaled Chicken Alfredo from 4 to 8
servings. The ingredient quantities doubled correctly.

## 13. AI Judgment

I would not trust AI-generated changes without
reviewing and testing them. During menu integration,
the application developed a syntax error that the
existing tests did not detect.

I corrected the error, manually verified the menu,
and added a syntax check to the CI workflow.

## 14. Security and Privacy

I used Bandit to review the Python source code.
It reported a low-severity B311 warning related
to random.choice.

Since the function is only used for meal suggestions
and not for passwords or security tokens, standard
random selection is appropriate for this purpose.

I also considered keeping credentials, environment
files, and unnecessary generated files out of Git.

## 15. Professional Handoff

The README provides instructions for installing
dependencies, running the application, executing
tests, and using Docker.

The repository also contains automated tests,
configuration files, a Dockerfile, GitHub Actions,
and development history to help another developer
understand and continue the project.

## 16. Final Self-Assessment

I am most proud of completing all three features
and increasing the automated tests from 7 to 24.

If I had another week, I would improve interactive
menu testing and input validation because the
existing unit tests do not cover every possible
application interaction.

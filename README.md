
# Recipe & Meal Planner

## Project Description

A Python command-line application that helps users
browse recipes, search for ingredients, plan weekly
meals, and generate grocery lists.

## Features

- List available recipes.
- Search recipes by name.
- Search recipes by ingredient.
- Filter recipes by category.
- View recipe details.
- Create and manage a seven-day meal plan.
- Generate a grocery list from planned meals.

## Requirements

- Python 3.12 or newer
- Git
- Docker (optional)

## Installation

Clone the repository:

    git clone https://github.com/StallmanDarl/CPS310-Final-Project

Create a virtual environment:

    python -m venv .venv

Activate it on Windows:

    .venv\Scripts\Activate.ps1

Install dependencies:

    python -m pip install -r requirements.txt

## Running the Application

    python app.py

## Running Tests

    python -m pytest -v

## Docker

Build the image:

    docker build -t recipe-meal-planner .

Run the application:

    docker run -it --rm recipe-meal-planner

Run tests inside Docker:

    docker run --rm recipe-meal-planner python -m pytest -v

## Project Structure

- app.py: Command-line interface.
- recipe_utils.py: Recipe and meal-planning functionality.
- recipes.json: Recipe data.
- config.json: Application configuration.
- test_recipe_utils.py: Automated tests.
- Dockerfile: Container configuration.
- .dockerignore: Files excluded from Docker builds.
- .github/workflows/tests.yml: Automated testing workflow.

## Configuration

The application uses config.json for its title,
recipe data filename, and default serving settings.

## Development

Features are developed using Git branches,
GitHub Issues, and pull requests.
Automated tests are run locally and through GitHub Actions.
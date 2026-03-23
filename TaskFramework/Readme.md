# Automation Task - Skoda Parts

## Overview
This project contains automated UI tests for search and checkout functionalities.

## Tools Used
- Python
- Selenium WebDriver
- Pytest

## Test Scenarios

### Search
- Validate search redirects correctly
- Validate search results list
- Validate search title
- Validate invalid search

### Checkout
- Add product to cart
- Validate cart page and product existence

## How to Run

1. Install dependencies:
pip install -r requirements.txt

2. Run tests:
pytest -v


## Notes
- Handled cookie popup
- Used explicit waits for stability
- Implemented Page Object Model

## Why I used Python & Selenium

I chose Python and Selenium for this automation task because:

- Python:
High readability and maintainability.
Wide ecosystem of testing libraries (pytest, unittest, requests) 
for UI, API, and backend validation.
Fast prototyping of automation frameworks.

- Selenium:
Industry-standard tool for cross-browser UI automation.
Supports flexible locator strategies and dynamic waits for reliable tests.
Integrates smoothly with Python, CI/CD pipelines, and reporting tools.

This stack allows me to write scalable, maintainable, and stable automated 
test suites for web applications, which aligns with best practices in modern SDET workflows.
# AI-Assisted Test Automation

![Tests](https://github.com/ThangamM/ai-assisted-test-automation/actions/workflows/tests.yml/badge.svg)

Automated UI tests for [Swag Labs](https://www.saucedemo.com), a public demo shop, written in Python with Playwright and BDD.

## What it shows

- Readable scenarios in Gherkin with reusable steps
- Page Object Model with separate locator files
- Data-driven purchases with different customers and products
- Content check of the downloaded PDF receipt
- Automatic test runs on every push with GitHub Actions
- Screenshots saved when a test fails

## Tools

Python, Playwright, pytest, pytest-bdd, pypdf, GitHub Actions

## Project structure

| Folder | Content |
|---|---|
| `features` | Scenarios in plain English |
| `step_defs` | Connects the sentences to the pages |
| `pages` | Page objects and shared actions |
| `locators` | Where the elements are on each page |
| `utils` | Helper to read PDF files |
| `tests` | Runs the feature files |

## How to run it

```
pip install -r requirements.txt
playwright install chromium
pytest
```

To watch the browser: `pytest --headed --slowmo 1000`

## What the tests and I found in the shop

**Bug: the item total isn't rounded**
- Steps: add the Onesie ($7.99) and the Fleece Jacket ($49.99), then go to the checkout overview
- Expected: Item total $57.98
- Actual: Item total $57.980000000000004
- Found by: the automated check that compares the item total with the sum of the prices
- Also seen by hand with four products in the cart
- Kept as an expected failure (`@xfail`), so the test shows when the bug is fixed

**Observation: the checkout fields have almost no validation**
- First name, last name and postal code accept any characters, only empty fields are rejected
- To clarify with the product owner: which values should be allowed

## Next step

AI failure triage: when a test fails, AI explains the likely cause and a tester makes the final decision.
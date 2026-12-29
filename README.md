# AI-Assisted Test Automation

![Tests](https://github.com/ThangamM/ai-assisted-test-automation/actions/workflows/tests.yml/badge.svg)

Automated UI tests for [Swag Labs](https://www.saucedemo.com), a public demo shop, written in Python with Playwright and BDD.

## What it shows

- Readable scenarios in Gherkin with reusable steps
- Page Object Model with separate locator files
- Automatic test runs on every push with GitHub Actions
- Screenshots saved when a test fails

## Tools

Python, Playwright, pytest, pytest-bdd, GitHub Actions

## Project structure

| Folder | Content |
|---|---|
| `features` | Scenarios in plain English |
| `step_defs` | Connects the sentences to the pages |
| `pages` | Page objects and shared actions |
| `locators` | Where the elements are on each page |
| `tests` | Runs the feature files |

## How to run it

```
pip install -r requirements.txt
playwright install chromium
pytest
```

To watch the browser: `pytest --headed --slowmo 1000`

## Next step

AI failure triage: when a test fails, AI explains the likely cause and a tester makes the final decision.
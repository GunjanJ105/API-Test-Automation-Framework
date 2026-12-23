
# API Test Automation Framework

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Pytest](https://img.shields.io/badge/Testing-Pytest-green)
![Requests](https://img.shields.io/badge/API-Requests-orange)
![CI](https://github.com/GunjanJ105/API-Test-Automation-Framework/actions/workflows/api-tests.yml/badge.svg)

## Overview

A Python-based API Test Automation Framework built using
Pytest and Requests to automate REST API testing for the
Restful-Booker practice API.

The framework covers CRUD operations, authentication,
positive and negative test scenarios, reusable fixtures,
parameterisation and CI/CD integration.

## Tech Stack

- Python
- Pytest
- Requests
- Git and GitHub
- GitHub Actions
- pytest-html

## Features

- Automated POST, GET, PUT, PATCH and DELETE requests
- API authentication and token handling
- Response status code validation
- JSON response validation
- Reusable Pytest fixtures
- Parameterised test cases
- Negative API testing
- HTML test reporting
- Automated execution through GitHub Actions

## Project Structure

```text
API-Test-Automation-Framework/
│
├── .github/
│   └── workflows/
│       └── api-tests.yml
│
├── tests/
│   ├── test_booking.py
│   ├── test_negative.py
│   └── test_parameterization.py
│
├── utils/
│   ├── __init__.py
│   └── api_helpers.py
│
├── reports/
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/GunjanJ105/API-Test-Automation-Framework.git
```

Navigate to the project:

```bash
cd API-Test-Automation-Framework
```

Create virtual environment:

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Execute Tests

Run all tests:

```bash
pytest -v
```

Run a specific test file:

```bash
pytest tests/test_booking.py -v
```

Generate HTML report:

```bash
pytest --html=reports/report.html --self-contained-html
```

## CI/CD Integration

GitHub Actions automatically executes the Pytest
suite whenever code is pushed to the main branch
or a pull request targets main.

## API Under Test

Restful-Booker Practice API

https://restful-booker.herokuapp.com/apidoc/index.html

## Author

Gunjan Jain

GitHub:
https://github.com/GunjanJ105

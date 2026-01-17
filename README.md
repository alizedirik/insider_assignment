# Insider Assignment - UI, API and Load Testing Framework

This project contains automated tests for:

* UI testing (Selenium + Pytest)
* API testing (Pytest + Requests)
* Load testing (Locust)

The goal is to provide a simple, readable and maintainable automation framework.

Tech stack

* Python 3.10+
* Pytest
* Selenium WebDriver
* Requests
* Locust
* Chrome, Firefox

Project structure

insider_assignment/
pages/        Page Object Model classes
tests/        UI and API tests
artifacts/    Screenshots on UI failures
locustfile.py Load test scenario
conftest.py   Pytest fixtures
pytest.ini
requirements.txt
README.md

Setup

1. Create virtual environment

python3 -m venv .venv
source .venv/bin/activate

2. Install dependencies

pip install -r requirements.txt

UI tests (Selenium)

Supported browsers: Chrome (default), Firefox

Run with Chrome:

pytest -m ui --browser=chrome

Run with Firefox:

pytest -m ui --browser=firefox

Headless mode:

pytest -m ui --browser=chrome --headless


API tests (Swagger Petstore)

API tests use the public Swagger Petstore API.

Run API tests:

pytest -m api

Base URL (default):
[https://petstore.swagger.io/v2](https://petstore.swagger.io/v2)

Override via environment variable:

export PETSTORE_BASE_URL=[https://petstore.swagger.io/v2](https://petstore.swagger.io/v2)


Load testing (Locust)

Load testing is implemented for the search module of n11.com using Locust.

Covered scenarios:

* Popular keyword search
* No-result keyword search
* Special character and encoding search

The assignment requirement specifies a single virtual user.

Run load test (headless):

locust -H [https://www.n11.com](https://www.n11.com) --headless -u 1 -r 1 -t 1m

Parameters:
-u  number of users
-r  spawn rate
-t  test duration

Run with web UI:

locust -H [https://www.n11.com](https://www.n11.com)

Open in browser:
[http://localhost:8089](http://localhost:8089)

Production environment limitation:

When running against n11.com production, HTTP 403 responses are returned.

Reason:

* Web Application Firewall
* Bot and automation traffic protection

This is expected for large production e-commerce systems.

In real projects, load tests are executed on:

* Staging or pre-production environments
* Whitelisted IP ranges
* Dedicated performance test endpoints

The scenario implementation is correct, but execution results are limited by production security controls.


Pytest markers

ui   Selenium UI tests
api  API tests


Notes

* Page Object Model is used for UI tests.
* Explicit waits are preferred over static sleeps.
* Selenium Manager is used for driver management.
* Screenshots are captured on UI test failures.


Author

Alize Dirik

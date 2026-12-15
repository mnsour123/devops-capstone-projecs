# Customer Accounts Microservice

![Build Status](https://github.com/mnsour123/devops-capstone-projecs/actions/workflows/ci-build.yaml/badge.svg)
[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Python 3.9](https://img.shields.io/badge/Python-3.9-green.svg)](https://shields.io/)

A RESTful Customer Accounts microservice built for the IBM DevOps Capstone Project. It supports creating, reading, updating, deleting and listing customer accounts, with automated tests, continuous integration, Docker and Kubernetes deployment.

## Features

- REST API for account management (CREATE, READ, UPDATE, DELETE, LIST)
- Test-driven development with at least 95% code coverage
- Continuous integration with GitHub Actions (flake8 linting and nosetests)
- Security headers (Flask-Talisman) and CORS policies
- Containerized with Docker and deployed to Kubernetes with a Tekton CD pipeline

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/accounts` | Create an account |
| GET | `/accounts` | List all accounts |
| GET | `/accounts/<id>` | Read an account |
| PUT | `/accounts/<id>` | Update an account |
| DELETE | `/accounts/<id>` | Delete an account |

## Data Model

| Name | Type | Optional |
|---|---|---|
| id | Integer | False |
| name | String(64) | False |
| email | String(64) | False |
| address | String(256) | False |
| phone_number | String(32) | True |
| date_joined | Date | False |

## Development

```
source bin/setup.sh
make install
nosetests
flask run
```

## License

Licensed under the Apache License. See [LICENSE](LICENSE).

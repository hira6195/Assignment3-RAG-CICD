# RAG System – Assignment 3

[![CI Pipeline](https://github.com/hira6195/Assignment3-RAG-CICD/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/hira6195/Assignment3-RAG-CICD/actions/workflows/ci.yml)

## Project Overview

This project is an intelligent Python-based Retrieval-Augmented Generation (RAG) application that retrieves relevant information from local documents and generates context-based answers using the retrieved information.

This project is extended with Git/GitHub version control, automated testing, and CI/CD pipeline development using GitHub Actions.

## Features

- Loads text documents from the local knowledge base.
- Splits documents into overlapping chunks.
- Generates text embeddings.
- Retrieves relevant information using cosine similarity.
- Builds prompts using retrieved context.
- Returns "I don't know" when the answer is not available.
- Includes offline automated tests.
- Supports code coverage and automated code quality checks.

## Project Structure

```text
Assignment3-RAG-CICD/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── documents/                  # Knowledge base text documents
│
├── src/                        # RAG application source code
│   ├── __init__.py
│   ├── rag.py
│   └── local_llm.py
│
├── tests/                      # Automated test cases
│   ├── __init__.py
│   ├── test_rag.py
│   └── test_local_llm.py
│
├── .gitignore
├── README.md
├── requirements.txt
├── pyproject.toml
├── evaluate.py
├── evaluation_questions.json
├── evaluation_results.json
├── make_report.py
└── ai_log.md
```

## Requirements

- Python 3.11
- Git
- GitHub account
- Docker (for containerization)
- GitHub Actions (for CI/CD)

## Setup Instructions

Clone the repository:

```bash
git clone https://github.com/hira6195/Assignment3-RAG-CICD.git
cd Assignment3-RAG-CICD
```

Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

Install project dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running Tests

Run the offline automated tests:

```bash
python -m pytest tests/ -q --import-mode=importlib
```

## Code Coverage

Run tests with coverage:

```bash
python -m pytest tests/ --cov=src --cov-report=term-missing --import-mode=importlib
```

**Current test results:**

- 35 tests passed.
- 100% overall code coverage.
- All tests run offline without paid API access.

## Code Quality

Run Ruff to check code quality:

```bash
python -m ruff check .
```

## Continuous Integration (CI)

GitHub Actions is used to automate:

- Running tests on pull requests and pushes to the main branch.
- Checking code quality using Ruff.
- Measuring test coverage.
- Testing on multiple Python versions.
- Saving coverage reports as workflow artifacts.

## Continuous Delivery (CD)

The planned CD pipeline uses Docker and GitHub Container Registry (GHCR) to:

- Build a Docker image.
- Publish the image using the commit SHA as its tag.
- Run a staging smoke test.
- Require manual approval before production deployment.
- Support manual rollback to an earlier image version.

## AI Usage Log

The file `ai_log.md` records AI prompts, generated suggestions, errors, corrections, and decisions made during development.

## Repository

GitHub: https://github.com/hira6195/Assignment3-RAG-CICD

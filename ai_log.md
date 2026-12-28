# AI Usage Log

## Entry 1: Text Chunking

**Prompt:** Help implement a Python function to split text into overlapping chunks.

**AI Output:** Suggested a `chunk_text()` function using a loop and a step size of `size - overlap`.

**Evaluation:** The basic logic worked, but input validation was important.

**Changes Made:** Added checks for invalid chunk size and overlap values.

## Entry 2: Cosine Similarity

**Prompt:** Help implement cosine similarity for comparing two vectors.

**AI Output:** Suggested calculating the dot product and vector magnitudes.

**Evaluation:** The implementation also needed to handle zero vectors safely.

**Changes Made:** Added a check to return `0` when either vector has zero magnitude.
## Entry 3: Unit Testing

**Prompt:** Help identify test cases for the RAG functions.

**AI Output:** Suggested tests for normal input, empty text, invalid overlap, and zero vectors.

**Evaluation:** An additional test was needed for negative overlap.

**Changes Made:** Added a negative-overlap test and corrected the missing pytest import.

## Entry 4: Mutation Testing

**Prompt:** Help analyze surviving mutations in the chunking function.

**AI Output:** Suggested checking whether the surviving mutations changed actual program behavior.

**Evaluation:** One mutation changed the `or` condition to `and`, which could allow invalid input.

**Changes Made:** Added a test to catch this issue. The mutation was killed successfully.
## Entry 5: RAG Evaluation

**Prompt:** Help compare different chunk sizes and overlap values.

**AI Output:** Suggested evaluating retrieval accuracy using two chunk configurations.

**Evaluation:** Both configurations achieved 100% hit rate@3 and correctly abstained on all 3 unanswerable questions.

**Changes Made:** Selected chunk size 500 and overlap 100 because it achieved the same accuracy with fewer chunks (20 instead of 31).

## Entry 6: Mutation Analysis

**Prompt:** Help analyze the remaining surviving mutations.

**AI Output:** Suggested reviewing whether surviving mutations actually changed the program's behavior.

**Evaluation:** Two mutations were reviewed and considered equivalent for the current implementation.

**Changes Made:** Documented both survivors. Final mutation score was 98.98%, with 195 mutations killed out of 197.

---

# Assignment 3 – AI Usage Log

## Entry 7: Project Setup and Virtual Environment

**Prompt:** How can I prepare my previous RAG project for Assignment 3 and keep its original files safe?

**AI Output:** Suggested copying the project into a separate folder, initializing a new Git repository, and creating a separate Python virtual environment.

**Errors or Missing Points:** Initially, the new project used the virtual environment from Assignment 2.

**User Changes:** Created and activated a separate virtual environment inside Assignment3-RAG-CICD using Python 3.11.9. The original Assignment 2 project was kept unchanged.

**Result:** Separate project environment successfully configured.

## Entry 8: README Documentation

**Prompt:** Help update the existing README for the Assignment 3 Git and CI/CD requirements.

**AI Output:** Suggested project overview, features, installation instructions, testing, coverage, CI, Docker, and release documentation.

**Errors or Missing Points:** The original README mentioned Python 3.14, which did not match the project's actual Python 3.11.9 environment. The original README also lacked CI/CD documentation.

**User Changes:** Updated the README with Python 3.11, setup instructions, testing commands, CI/CD information, and repository details.

**Result:** README updated for Assignment 3.

## Entry 9: Dependency Installation

**Prompt:** Help configure the required testing and code quality tools for GitHub Actions.

**AI Output:** Suggested installing pytest, pytest-cov, and Ruff in a separate virtual environment and recording their versions in requirements.txt.

**Errors or Missing Points:** The first Ruff installation failed because the downloaded package hash did not match the expected hash.

**User Changes:** Cleared the pip cache, downloaded Ruff without using the cache, created a separate Assignment 3 environment, and successfully installed the required packages.

**Result:** pytest 9.2.0, pytest-cov 7.1.0, and Ruff 0.17.8 installed successfully.

## Entry 10: Ruff Code Quality and Test Correction

**Prompt:** Help fix Ruff errors in the RAG test files without breaking existing tests.

**AI Output:** Suggested correcting import ordering, removing unnecessary import aliases, and checking duplicate test functions.

**Errors or Missing Points:** The initial suggestion to remove a duplicate test function was incomplete. It did not account for an incorrectly nested fake_llm function, which caused an F823 error.

**Rejected and Corrected AI Output:** The initial deletion instruction was not sufficient. The test file was compared with the original Assignment 2 version, and a corrected version was prepared instead.

**User Changes:** Corrected imports, removed duplicate test logic, fixed the fake_llm scope, and updated the test file.

**Result:** Ruff checks passed and all 35 tests passed.

## Entry 11: Test Coverage Verification

**Prompt:** Help verify the automated tests and achieve the required minimum coverage for Assignment 3.

**AI Output:** Suggested running pytest with coverage reports and enforcing a minimum coverage threshold of 70%.

**Errors or Missing Points:** The test suite needed to be rerun after correcting the test file.

**User Changes:** Ran the complete offline test suite and coverage command after the corrections.

**Result:** 35 tests passed with 100% overall source code coverage.

## Entry 12: GitHub Actions CI Workflow

**Prompt:** Help create a secure GitHub Actions workflow that satisfies the Assignment 3 continuous integration requirements.

**AI Output:** Suggested a workflow with push and pull request triggers, Python version matrix, Ruff checks, pytest coverage, dependency caching, coverage artifact upload, and read-only token permissions.

**Errors or Missing Points:** The workflow has been created locally but its execution on GitHub has not yet been verified.

**User Changes:** Created .github/workflows/ci.yml with Python 3.11 and 3.12, Ruff, pytest, a 70% coverage threshold, pip caching, coverage artifacts, and contents: read permissions.

**Result:** CI workflow file created. GitHub Actions execution is pending.



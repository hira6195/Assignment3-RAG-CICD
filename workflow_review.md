\# AI Workflow Security Review



\## 1. Security Problems in the Supplied Workflow



The supplied GitHub Actions workflow contains the following security issues:



1\. \*\*Using `pull\_request\_target`:\*\* This event runs with access to the base repository's permissions and secrets. Running untrusted pull request code can expose sensitive information.



2\. \*\*Excessive permissions:\*\* `permissions: write-all` gives the workflow more permissions than required. This increases security risks if the workflow is compromised.



3\. \*\*Unsafe PR checkout:\*\* `allow-unsafe-pr-checkout: true` allows potentially untrusted pull request code to be checked out in a privileged workflow.



4\. \*\*Secret exposure:\*\* Printing `${{ secrets.API\_KEY }}` can expose sensitive information in workflow logs.



5\. \*\*Untrusted third-party action:\*\* Using `some-user/setup-tool@main` is risky because the main branch can change. A compromised update could execute malicious code.



6\. \*\*Ignoring test failures:\*\* `pytest || true` hides test failures and allows the workflow to continue even when tests fail.



7\. \*\*Shell injection risk:\*\* Directly inserting the pull request title into a shell command can allow malicious input to affect command execution.



\## 2. Security Improvements



\- Use `pull\_request` instead of `pull\_request\_target` for normal CI testing.

\- Give only the minimum required permissions.

\- Do not enable unsafe pull request checkout.

\- Never print API keys or secrets in logs.

\- Use trusted third-party actions pinned to verified commit SHAs.

\- Remove `|| true` so test failures stop the workflow.

\- Pass untrusted user input through environment variables instead of directly inserting it into shell commands.



\## 3. Corrected Secure Workflow



The following secure workflow uses the existing CI checks and follows the principle of least privilege.



```yaml

name: CI Pipeline



on:

&#x20; push:

&#x20;   branches:

&#x20;     - main

&#x20; pull\_request:

&#x20;   branches:

&#x20;     - main



permissions:

&#x20; contents: read



jobs:

&#x20; test:

&#x20;   runs-on: ubuntu-latest



&#x20;   strategy:

&#x20;     fail-fast: false

&#x20;     matrix:

&#x20;       python-version: \["3.11", "3.12"]



&#x20;   steps:

&#x20;     - name: Checkout repository

&#x20;       uses: actions/checkout@v7



&#x20;     - name: Set up Python

&#x20;       uses: actions/setup-python@v7

&#x20;       with:

&#x20;         python-version: ${{ matrix.python-version }}

&#x20;         cache: pip

&#x20;         cache-dependency-path: requirements.txt



&#x20;     - name: Install dependencies

&#x20;       run: python -m pip install -r requirements.txt



&#x20;     - name: Run Ruff

&#x20;       run: python -m ruff check src tests



&#x20;     - name: Run tests with coverage

&#x20;       run: >

&#x20;         python -m pytest tests/

&#x20;         --cov=src

&#x20;         --cov-report=term-missing

&#x20;         --cov-fail-under=70

&#x20;         --import-mode=importlib

```



\## 4. Conclusion



The original workflow was insecure because it used excessive permissions, unsafe checkout settings, exposed secrets, and ignored test failures. The corrected workflow uses limited permissions and runs code quality and automated tests safely. These changes improve the security and reliability of CI.


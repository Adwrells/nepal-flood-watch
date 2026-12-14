# Development rules

## Test-driven development

- For new behavior, behavior changes, and bug fixes, write a focused test before changing the implementation. Run it and confirm it fails for the expected reason.
- Make the smallest implementation change that passes the test. Refactor with the tests green and rerun them after refactoring.
- Use pytest for backend tests. Put tests in `backend/tests/` and follow the existing conventions in `backend/pytest.ini`. Use fixtures or mocks for external feeds so tests run without live services.
- For browser behavior, write a focused browser regression check before the change and verify it in Chromium. Use the pytest suite for any backend behavior the feature changes.
- Before shipping behavior changes, run the full backend suite from `backend/` with `python -m pytest` in the project environment. Record the checks run and any that could not run.
- Documentation-only and other behavior-preserving text edits do not require a new test.

## Security checks before pushing

Run these checks before pushing repository changes, including documentation changes.

- [Bandit](https://github.com/PyCQA/bandit) scans `backend/app/` and `launch.py` for Python security issues.
- [pip-audit](https://github.com/pypa/pip-audit) checks the project environment against known Python package advisories. Install dependencies from the current requirements before auditing.
- [Gitleaks](https://github.com/gitleaks/gitleaks) checks Git history and the working directory for secrets. Use redacted output and keep scan reports outside the repository.
- [Semgrep](https://github.com/semgrep/semgrep) scans the backend, frontend, and launcher with the Python, JavaScript, and OWASP Top Ten rule sets.

Review and resolve actionable findings before pushing. Record the scope, results, and reason for dismissing any finding without including secret values. If a scan cannot run, report the blocker and hold the push.

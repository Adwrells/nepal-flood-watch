# Development rules

## Test-driven development

- For new behavior, behavior changes, and bug fixes, write a focused test before changing the implementation. Run it and confirm it fails for the expected reason.
- Make the smallest implementation change that passes the test. Refactor with the tests green and rerun them after refactoring.
- Use pytest for backend tests. Put tests in `backend/tests/` and follow the existing conventions in `backend/pytest.ini`. Use fixtures or mocks for external feeds so tests run without live services.
- For browser behavior, write a focused browser regression check before the change and verify it in Chromium. Use the pytest suite for any backend behavior the feature changes.
- Before shipping behavior changes, run the full backend suite from `backend/` with `python -m pytest` in the project environment. Record the checks run and any that could not run.
- Documentation-only and other behavior-preserving text edits do not require a new test.

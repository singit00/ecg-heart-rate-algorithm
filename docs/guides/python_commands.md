
# Python Commands Reference

## Environment Management

| Command | Description |
|---|---|
| `python --version` | Displays the active Python version. |
| `python -m venv .venv` | Creates a virtual environment. |

## Dependency Management

| Command | Description |
|---|---|
| `python -m pip list` | Lists installed Python packages. |
| `python -m pip check` | Checks dependency compatibility. |
| `python -m pip install -r requirements.txt` | Installs project dependencies. |
| `python -m pip freeze` | Lists installed packages in requirements format. |

## Automated Testing

| Command | Description |
|---|---|
| `python -m pytest` | Executes all tests. |
| `python -m pytest -v` | Executes tests with detailed output. |
| `python -m pytest -q` | Executes tests with compact output. |
| `python -m pytest -x` | Stops after the first failed test. |
| `python -m pytest -v --junitxml=reports/junit.xml` | Executes tests and generates a JUnit report. |

## Static Code Analysis with Ruff

Ruff is used to enforce Python coding standards, organize
imports and detect potential code quality issues.

The Ruff configuration is defined in `pyproject.toml`.

| Command | Description |
|---------|-------------|
| `python -m ruff --version` | Display the installed Ruff version. |
| `python -m ruff check .` | Perform static code analysis on the entire project. |
| `python -m ruff check tests/` | Analyze only the test files. |
| `python -m ruff check . --statistics` | Display detected issues grouped by rule. |
| `python -m ruff check . --fix` | Automatically resolve safely fixable lint issues. |
| `python -m ruff check . --select I001 --fix` | Automatically organize Python imports. |
| `python -m ruff check tests/ --select I001 --fix` | Automatically organize imports in test files. |

### Ruff Rules

| Rule | Description |
|------|-------------|
| E402 | Module-level import not at the top of the file. |
| I001 | Unsorted or incorrectly formatted imports. |
| N999 | Invalid Python module name. |
| RUF059 | Unused unpacked variable. |

### Configuration

Ruff rules and project-specific exceptions are centrally
managed in `pyproject.toml`.

The existing `Logger` package is intentionally excluded
from the N999 naming check in its `__init__.py` file.

Unsafe automatic fixes should not be applied without
reviewing their potential impact on existing functionality.

## Pytest Configuration

The pytest configuration is centrally managed in
`pyproject.toml`.

The project root is configured as the Python search path,
and the `tests/` directory is used for default test
discovery.

This eliminates the need for individual `sys.path.insert()`
statements in the test files.

## Local Quality Verification

Before committing source code changes, execute the
following commands:

### 1. Verify Python Dependencies

```bash
python -m pip check
```

### 2. Run Static Code Analysis

```bash
python -m ruff check .
```

### 3. Run Automated Tests

```bash
MPLBACKEND=Agg python -m pytest -v
```

### 4. Generate the JUnit Test Report

```bash
MPLBACKEND=Agg python -m pytest -v --junitxml=reports/junit.xml
```

### Acceptance Criteria

- All Python dependencies are compatible.
- All Ruff checks pass.
- All automated tests pass.
- The JUnit test report is successfully generated.
- Existing ECG algorithm functionality is preserved.

All quality checks should pass before committing and
pushing changes to the remote repository.

## Code Coverage with pytest-cov

pytest-cov measures the percentage of application code
executed by automated tests.

Coverage configuration is centrally managed in
`pyproject.toml`.

| Command | Description |
|---------|-------------|
| `python -m pip show pytest-cov` | Display the installed pytest-cov version. |
| `python -m coverage --version` | Display the installed coverage.py version. |
| `MPLBACKEND=Agg python -m pytest -v --cov` | Run automated tests with coverage measurement. |
| `MPLBACKEND=Agg python -m pytest -v --cov --cov-report=term-missing` | Display coverage statistics and uncovered lines. |
| `MPLBACKEND=Agg python -m pytest -v --cov --cov-report=html` | Generate an HTML coverage report. |
| `MPLBACKEND=Agg python -m pytest -v --cov --cov-report=xml` | Generate an XML coverage report. |
| `explorer.exe reports/htmlcov/index.html` | Open the HTML coverage report on Windows. |
| `python -m coverage erase` | Remove previously collected coverage data. |

### Generate All Test and Coverage Reports

```bash
MPLBACKEND=Agg python -m pytest -v \
  --cov \
  --cov-report=term-missing \
  --cov-report=html \
  --cov-report=xml \
  --junitxml=reports/junit.xml
```

### Generated Reports

| File | Purpose |
|------|---------|
| `reports/junit.xml` | Automated test results. |
| `reports/coverage.xml` | Machine-readable coverage report. |
| `reports/htmlcov/index.html` | Interactive HTML coverage report. |
| `.coverage` | Raw coverage measurement data. |

Generated reports are excluded from Git version control.

### Coverage Configuration

- Statement coverage measurement.
- Package-based source selection.
- Subprocess coverage enabled.
- Relative source paths enabled.
- Minimum required coverage: 85%.

### Sprint 2 Coverage Baseline

- Initial coverage: 77.56%.
- Improved coverage: 87.80%.
- Automated tests: 13 passed.
- Minimum coverage threshold: 85%.

Code coverage is a quality indicator but does not
guarantee complete functional correctness.

## Regression Testing

| Command | Description |
|---------|-------------|
| `python -m pytest tests/test_logger.py -v` | Execute logger regression tests. |
| `python -m pytest tests/test_ecg_regression.py -v` | Execute ECG boundary condition tests. |
| `python -m pytest tests/test_preprocessing.py -v` | Execute preprocessing tests. |
| `python -m pytest tests/test_cli_smoke.py -v` | Verify end-to-end CLI execution. |

## Coverage Quality Gate Verification

| Command | Description |
|---------|-------------|
| `python -m pytest --cov --cov-report=term-missing` | Execute tests with the configured coverage threshold. |
| `python -m pytest --cov --cov-fail-under=100` | Temporarily override the threshold to verify failure handling. |

A failed coverage quality gate returns a non-zero
exit status even when all functional tests pass.

## VS Code Quality Verification

The launch.json configuration provides dedicated
execution options for:

- Automated tests
- Regression tests
- Static code analysis
- Dependency verification
- Test execution and coverage report generation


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

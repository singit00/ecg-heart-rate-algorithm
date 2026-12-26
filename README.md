# ECG Heart Rate Algorithm

A Python-based signal processing project for estimating heart rate from electrocardiogram (ECG) recordings and evaluating R-peak detection against reference annotations.

The project processes locally stored ECG data offline, generates plots and reports, and supports automated software testing. It is intended for engineering, learning and experimentation, not clinical use or diagnosis.

[![ECG Algorithm CI](https://github.com/singit00/ecg-heart-rate-algorithm/actions/workflows/ci.yml/badge.svg)](https://github.com/singit00/ecg-heart-rate-algorithm/actions/workflows/ci.yml)

## Features

- Load ECG recordings and reference annotations in WFDB format.
- Analyze a configurable signal segment or the entire recording.
- Analyze the frequency spectrum using the Fast Fourier Transform (FFT).
- Apply a zero-phase Butterworth bandpass filter.
- Detect R-peaks using configurable minimum peak distance and prominence.
- Calculate RR intervals and instantaneous heart rate in beats per minute (BPM).
- Compare detected peaks with reference beats and report sensitivity, positive predictive value (PPV) and timing errors.
- Generate signal plots, text reports and duration-specific log files.
- Run automated unit, integration and end-to-end smoke tests.

## Technology Stack

| Technology | Purpose |
| --- | --- |
| Python 3.12 | Application development |
| NumPy | Numerical computation |
| SciPy | Signal filtering and peak detection |
| Pandas | Project dependency |
| Matplotlib | Data visualization |
| WFDB | ECG recordings and annotations |
| pytest | Automated software testing |
| Git | Version control |
| GitHub Actions | Continuous integration (Sprint 1) |

## Project Structure

## Repository Structure

## Repository Structure

## Repository Structure

```text
ecg-heart-rate-algorithm/
├── .github/
│   └── workflows/
│       └── ci.yml
├── .vscode/
│   ├── extensions.json
│   ├── launch.json
│   ├── settings.json
│   └── tasks.json
├── common/
│   ├── __init__.py
│   ├── plot.py
│   └── report.py
├── data/
│   ├── 100.atr
│   ├── 100.dat
│   └── 100.hea
├── docs/
│   ├── devops/
│   │   ├── sprint_01.md
│   │   └── sprint_02.md
│   └── guides/
│       ├── git_commands.md
│       └── python_commands.md
├── Logger/
│   ├── __init__.py
│   └── logger.py
├── src/
│   ├── __init__.py
│   ├── filtering.py
│   ├── frequency_analysis.py
│   ├── heart_rate.py
│   ├── load_ecg.py
│   ├── peak_detection.py
│   ├── preprocessing.py
│   └── validation.py
├── tests/
│   ├── test_cli_smoke.py
│   ├── test_ecg_regression.py
│   ├── test_filtering.py
│   ├── test_heart_rate.py
│   ├── test_logger.py
│   ├── test_peak_detection.py
│   ├── test_pipeline.py
│   ├── test_plot_pipeline.py
│   ├── test_preprocessing.py
│   └── test_validation.py
├── .gitignore
├── config.json
├── ecg.code-workspace
├── LICENSE
├── main.py
├── pyproject.toml
├── README.md
└── requirements.txt
```

### Generated Output

The following directories and files are generated during
application execution, automated testing and code coverage
measurement:

```text
├── .venv/
├── logs/
├── reports/
│   ├── htmlcov/
│   │   └── index.html
│   ├── coverage.xml
│   └── junit.xml
├── .coverage
├── .pytest_cache/
└── .ruff_cache/
```

Generated outputs are not maintained as source code in the
Git repository.

This structure reflects the repository cleanup and planned Sprint 1 integration. The obsolete experimental entry point and legacy utility module are no longer required. Other package initialization files are omitted for clarity. Copy the Sprint 1 implementation files into the project before using the CI workflow or running the new smoke test.

## Getting Started

### Prerequisites

- Python 3.12
- Git (for version control)
- Visual Studio Code (optional)

Open the project root in VS Code or a terminal.

### Create a virtual environment

Windows (PowerShell):

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

If a working virtual environment already exists, simply activate it. Do not copy virtual environments between operating systems.

### Install dependencies

```bash
python -m pip install -r requirements.txt
python -m pip check
```

The Sprint 1 version of `requirements.txt` pins the direct dependencies to the versions found in the original Python 3.12.5 environment. Transitive dependencies are not locked yet.

## Configuration

The application reads its settings from `config.json` in the project root.

Example configuration from the uploaded project:

```json
{
    "record": "100",
    "duration": 20,
    "plots_directory": "docs/plots",
    "plots_extension": ".png",
    "filter": {
        "lowcut_hz": 0.5,
        "highcut_hz": 40.0,
        "order": 4
    },
    "peak_detection": {
        "min_distance_seconds": 0.5,
        "prominence": 0.5
    },
    "validation": {
        "tolerance_ms": 50
    }
}
```

| Parameter | Description |
| --- | --- |
| `record` | Name of a locally available WFDB record |
| `duration` | Signal duration in seconds; use `0` for the entire recording |
| `plots_directory` | Output directory for plots and reports |
| `plots_extension` | Image format, e.g. `.png` |
| `filter.lowcut_hz` / `filter.highcut_hz` | Bandpass cutoff frequencies in Hz |
| `filter.order` | Butterworth filter order |
| `peak_detection.min_distance_seconds` | Minimum separation between detected peaks |
| `peak_detection.prominence` | Minimum peak prominence in signal amplitude units |
| `validation.tolerance_ms` | Matching tolerance between detected and reference peaks |

The duration must not exceed the recording length. Very short segments may not be long enough for filtering or heart rate estimation. Filter cutoff frequencies must be compatible with the sampling frequency.

## Running the Application

```bash
python main.py
```

The application loads the first signal channel of the selected record, processes the requested segment and saves its outputs to disk. Plots are generated without opening interactive windows.

## Signal Processing Pipeline

```mermaid
flowchart TD
    A["Load ECG record and sampling frequency"] --> B["Select signal segment"]
    B --> C["Analyze raw signal with FFT"]
    B --> D["Butterworth bandpass filter"]
    D --> E["Detect R-peaks"]
    E --> F["Calculate RR intervals"]
    F --> G["Calculate heart rate"]
    E --> H["Compare with reference annotations"]
    C --> I["Plots, reports and logs"]
    G --> I
    H --> I
```

Heart rate is calculated from consecutive R-peaks:

- RR interval (seconds) = difference between R-peak sample indices / sampling frequency.
- Instantaneous heart rate (BPM) = 60 / RR interval (seconds).

Heart rate calculation is skipped if fewer than two peaks are detected.

## Data and Validation

The project includes local MIT-BIH Arrhythmia Database record `100`, sampled at 360 Hz, with two ECG channels. The current implementation processes the first channel (MLII).

For validation, the implementation includes only annotation symbols `N` and `A` and compares detected peaks with the selected reference beats using the configured tolerance. Each reference beat can be matched at most once.

The reported metrics include:

- True positives (TP), false positives (FP) and false negatives (FN).
- Sensitivity = TP / (TP + FN).
- Positive predictive value (PPV) = TP / (TP + FP).
- Mean and maximum absolute timing error.

These metrics describe the selected record segment and annotation classes; they do not establish clinical accuracy or generalization to other ECG recordings. Comprehensive validation and additional test data remain future work.

## Generated Outputs

For record `100` and a duration of 20 seconds, the default output locations are:

```text
docs/plots/100/20_s/
├── ecg_raw.png
├── ecg_frequency_spectrum.png
├── ecg_raw_vs_filtered_ecg.png
├── ecg_r_peaks_detected.png
├── ecg_instantaneous_heart_rate.png
└── ecg_raw_config.txt

logs/
└── 20_s_log.txt
```

Heart rate plots require at least two detected peaks. An additional false-positive analysis plot is generated when applicable. The report contains signal statistics and filter settings, while log files contain heart rate and validation information.

For the full recording (`duration: 0`), the output folder is `docs/plots/100/full/` and the log file is `logs/full_log.txt`.

Repeated runs with the same record and duration overwrite same-named plots and reports, while log files are appended. Optional plots from previous runs may remain. Change the output directory or archive existing outputs to keep separate experiments.

## Automated Tests

Run all tests:

```bash
python -m pytest -v
```

Run a specific test file:

```bash
python -m pytest tests/test_heart_rate.py -v
```

Generate a JUnit XML report:

```bash
python -m pytest -v --junitxml=reports/junit.xml
```

| Test area | Number of tests after Sprint 1 |
| --- | ---: |
| Bandpass filtering | 1 |
| Heart rate and RR intervals | 4 |
| R-peak detection | 2 |
| Signal processing pipeline | 1 |
| Plot generation | 1 |
| Validation metrics | 2 |
| CLI smoke test | 1 |
| **Total** | **12** |

The original project contains 11 tests. With the Sprint 1 smoke test, all 12 passed in a local Linux test run using Python 3.12.16 and the pinned direct dependencies. The smoke test runs the real application in an isolated temporary directory and checks the report, PNG outputs and duration-prefixed log. A second isolated test run after removing the obsolete modules also passed all 12 tests (6.33 seconds).

In VS Code, select the virtual environment with **Python: Select Interpreter**, then configure pytest using **Python: Configure Tests** and the `tests` folder.

### Optional VS Code tasks and debugging

Configure `.vscode/tasks.json` to run all tests, run the current test file, or generate the JUnit report. Use **Tasks: Run Task** from the Command Palette.

For debugging, add a pytest launch configuration to `.vscode/launch.json` using the `debugpy` debugger and `pytest` as the module. Set breakpoints in tests or application code, then start the selected configuration with F5. These configurations are optional local development enhancements and do not require changes to the ECG algorithm.

All local test commands, VS Code configurations and the CI workflow use the same pytest suite.

## Continuous Integration

After the Sprint 1 files are integrated, `.github/workflows/ci.yml` defines the **ECG Algorithm CI** workflow for pushes, pull requests and manual runs on GitHub Actions.

The workflow checks out the repository, sets up Python 3.12, installs and checks dependencies, runs pytest and uploads the JUnit test report as a workflow artifact.

The workflow uses a headless Matplotlib backend and does not require a graphical desktop environment.

**Status:** The test suite has been verified locally. The first actual GitHub Actions run must still be completed and reviewed in the GitHub repository.

## Continuous Integration and Software Quality

The ECG Heart Rate Algorithm uses GitHub Actions to
automatically verify software quality on pushes and
pull requests.

### Quality Tools

| Tool | Purpose |
|------|---------|
| Ruff | Static code analysis |
| Pytest | Automated functional and regression testing |
| pytest-cov | Code coverage measurement |
| GitHub Actions | Continuous Integration |
| Coverage.py | Statement and subprocess coverage |

### Quality Gates

The CI pipeline enforces the following requirements:

- Python dependencies must be compatible.
- All Ruff checks must pass.
- All automated tests must pass.
- Statement coverage must be at least 85%.

### CI Architecture

```mermaid
flowchart TD
    A[Git Push or Pull Request]
    A --> B[GitHub Actions]
    B --> C[Install Dependencies]
    C --> D[Dependency Verification]
    D --> E[Ruff Static Analysis]
    E --> F[Automated Tests]
    F --> G[Coverage Quality Gate]
    G --> H[Upload Test and Coverage Reports]
```

### Sprint 2 Verification Results

| Metric | Result |
|--------|--------|
| Automated test cases | 21 |
| Passed local tests | 21 |
| Local statement coverage | 88.58% |
| Minimum coverage threshold | 85% |
| Logger statement coverage | 100% |
| Ruff findings | 0 |
| GitHub Actions positive verification | Passed |

### CI Artifacts

The CI workflow generates:

- JUnit XML test results
- XML coverage reports
- HTML coverage reports

## DevOps Documentation

- [Sprint 1 - Continuous Integration](docs/devops/sprint_01.md)
- [Sprint 2 - Software Quality Engineering](docs/devops/sprint_02.md)

## Developer Guides

- [Git Commands Reference](docs/guides/git_commands.md)
- [Python Commands Reference](docs/guides/python_commands.md)

## DevOps Roadmap

| Sprint | Objective |
| --- | --- |
| 1 — Continuous Integration | Repository hygiene, dependency versioning, CI workflow and automated tests |
| 2 — Software Quality | Ruff, coverage reporting and additional regression tests |
| 3 — Docker & Continuous Delivery | Containerized execution, automated builds and release versioning |
| 4 — Monitoring & Project Completion | Performance metrics, monitoring concept, GUI integration assessment and end-to-end verification |

Docker, monitoring and release automation are planned enhancements, not existing production features.

## Repository Hygiene

Do not commit virtual environments, caches, generated logs or temporary test reports. Review generated plots and already tracked output files separately. Before publishing, verify that the source code, data and Git history are authorized for the target repository and that the applicable software and dataset licenses are respected.

## Data Attribution and Disclaimer

The input recording is identified in the project as record 100 of the MIT-BIH Arrhythmia Database. Retain the original data attribution and comply with the applicable dataset terms.

This repository is an engineering and educational project. It is not a clinically validated medical device and must not be used for diagnosis, treatment decisions or clinical monitoring.

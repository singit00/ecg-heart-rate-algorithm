# Sprint 2 - Software Quality Engineering

## Objective

Extend the Continuous Integration foundation established
in Sprint 1 with automated software quality verification,
code coverage measurement and regression testing.

## Implementation

- Integrated Ruff static code analysis.
- Centralized configuration in pyproject.toml.
- Integrated pytest-cov and subprocess coverage.
- Implemented an 85% minimum coverage threshold.
- Added preprocessing, logging and ECG regression tests.
- Extended VS Code launch configurations.
- Extended GitHub Actions with automated quality gates.
- Implemented HTML, XML and JUnit report generation.
- Performed positive and negative quality gate experiments.

## Verification Results

| Metric | Result |
|--------|--------|
| Sprint 1 test cases | 12 |
| Sprint 2 test cases | 21 |
| Initial measured coverage | 77.56% |
| Final local statement coverage | 88.58% |
| Minimum coverage threshold | 85% |
| Logger statement coverage | 100% |
| Ruff findings | 0 |
| Final local test execution time | 7.05 seconds |

## CI Quality Gate Verification

| Workflow | Scenario | Observed result |
|----------|----------|-----------------|
| Run #7 | Valid Sprint 2 implementation | Success |
| Run #8 | Intentional Ruff violation | Failure |
| Run #9 | Temporary 100% coverage threshold | Failure |

The insufficient-coverage experiment was also confirmed
locally: all 21 functional tests passed, but the
coverage threshold was not satisfied.

Both intentional failure experiments were performed on
an isolated verification branch, which was subsequently
deleted locally and remotely.

The original 85% coverage threshold was restored.

## Lessons Learned

- Passing functional tests does not guarantee sufficient
  code coverage.
- Subprocess execution requires explicit coverage
  configuration.
- Statement coverage does not guarantee complete
  functional correctness.
- Positive and negative testing are both necessary
  when validating CI quality gates.
- Temporary branches protect existing development work
  during controlled experiments.

## Next Steps

Sprint 3 will build upon the software quality foundation
and extend the project towards containerization and
deployment automation.
"""Regression tests for the ECG logging configuration."""


import json
import subprocess
import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]


LOGGER_SCRIPT = """
import json
import logging
import sys
from pathlib import Path

import Logger.logger as logger_module

logger_module.__file__ = str(
    Path(sys.argv[1]) / "Logger" / "logger.py"
)

duration = json.loads(sys.argv[2])

logger = logger_module.setup_logger(duration=duration)
logger.info("ECG regression test message")

logging.shutdown()
"""


@pytest.mark.parametrize(
    ("duration", "expected_filename"),
    [
        (None, "config_log.txt"),
        (0, "full_log.txt"),
        (10, "10_s_log.txt"),
    ],
)
def test_logger_creates_expected_log_file(
    tmp_path,
    duration,
    expected_filename,
):
    # Act
    result = subprocess.run(
        [
            sys.executable,
            "-c",
            LOGGER_SCRIPT,
            str(tmp_path),
            json.dumps(duration),
        ],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )

    # Assert successful execution
    assert result.returncode == 0, (
        result.stdout + result.stderr
    )

    # Assert log file creation
    log_file = tmp_path / "logs" / expected_filename

    assert log_file.is_file()

    # Assert log content
    content = log_file.read_text(encoding="utf-8")

    assert "Logger initialized" in content
    assert "ECG regression test message" in content
    assert "INFO" in content
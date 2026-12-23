
"""Check the real application entry point without modifying local outputs."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys


def test_main_creates_report_plots_and_duration_log(tmp_path):
    root = Path(__file__).resolve().parents[1]

    # Create an isolated project environment.
    for directory in ("src", "common", "Logger", "data"):
        shutil.copytree(
            root / directory,
            tmp_path / directory,
            ignore=shutil.ignore_patterns(
                "__pycache__", "*.pyc"
            ),
        )

    shutil.copy2(
        root / "main.py",
        tmp_path / "main.py"
    )

    # Prepare a deterministic test configuration.
    config = json.loads(
        (root / "config.json").read_text(
            encoding="utf-8-sig"
        )
    )

    config.update(
        record="100",
        duration=10,
        plots_directory="docs/plots",
        plots_extension=".png",
    )

    (tmp_path / "config.json").write_text(
        json.dumps(config),
        encoding="utf-8"
    )

    # Execute the application.
    result = subprocess.run(
        [sys.executable, str(tmp_path / "main.py")],
        cwd=tmp_path,
        env={**os.environ, "MPLBACKEND": "Agg"},
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )

    # Verify successful application execution.
    assert result.returncode == 0, (
        result.stdout + result.stderr
    )

    # Verify the generated ECG report.
    output = (
        tmp_path / "docs" / "plots" / "100" / "10_s"
    )

    report = (
        output / "ecg_raw_config.txt"
    ).read_text(encoding="utf-8")

    assert "Number of samples: 3600" in report
    assert "FILTER CONFIGURATION" in report

    # Verify the generated PNG plots.
    for name in (
        "ecg_raw",
        "ecg_frequency_spectrum",
        "ecg_raw_vs_filtered_ecg",
        "ecg_r_peaks_detected",
        "ecg_instantaneous_heart_rate",
    ):
        assert (
            output / f"{name}.png"
        ).read_bytes().startswith(b"\x89PNG")

    # Verify duration-specific logging.
    log = (
        tmp_path / "logs" / "10_s_log.txt"
    ).read_text(encoding="utf-8")

    assert "Detected R-peaks:" in log
    assert "Report saved to" in log

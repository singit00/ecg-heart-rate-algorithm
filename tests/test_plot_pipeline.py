import json

from main import ROOT, run


def test_ten_seconds(tmp_path):
    config = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
    config.update(duration=10, plots_directory=str(tmp_path))
    report = run(config)
    text = report.read_text(encoding="utf-8")
    assert "Number of samples: 3600" in text
    assert text.count("FILTER CONFIGURATION") == 1
    for name in ("ecg_raw", "ecg_frequency_spectrum", "ecg_raw_vs_filtered_ecg",
                 "ecg_r_peaks_detected", "ecg_instantaneous_heart_rate"):
        assert (report.parent / (name + ".png")).read_bytes().startswith(b"\x89PNG")

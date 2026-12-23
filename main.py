import json
import logging
from pathlib import Path

import numpy as np

from Logger.logger import setup_logger
from common.plot import Plot
from common.report import save_ecg_statistics, append_filter_configuration
from src.load_ecg import load_ecg
from src.frequency_analysis import calculate_fft
from src.filtering import bandpass_filter
from src.peak_detection import detect_r_peaks
from src.heart_rate import calculate_rr_intervals, calculate_heart_rate
from src.validation import load_reference_beats, evaluate_detection, calculate_metrics

ROOT = Path(__file__).resolve().parent
logger = logging.getLogger(__name__)


def run(config):
    ecg, fs = load_ecg(config["record"])
    duration = config["duration"]
    count = int(duration * fs) if duration else len(ecg)
    if not 0 < count <= len(ecg):
        raise ValueError("Choose a duration within the record or 0 for the full record.")
    raw = ecg[:count]
    time = np.arange(len(raw)) / fs
    plotter = Plot(config)
    report = plotter.directory / "ecg_raw_config.txt"
    save_ecg_statistics(raw, fs, report)
    plotter.plot_signal(time, raw, "ecg_raw", "Raw ECG Signal")

    frequencies, magnitude = calculate_fft(raw, fs)
    plotter.plot_signal(frequencies, magnitude, "ecg_frequency_spectrum",
                        "Frequency Spectrum of ECG", "Frequency [Hz]", "Magnitude")

    settings = config["filter"]
    filtered = bandpass_filter(raw, fs, lowcut=settings["lowcut_hz"],
                               highcut=settings["highcut_hz"], order=settings["order"])
    append_filter_configuration(report, config)
    plotter.plot_filtered_ecg(time, raw, filtered)

    peaks = detect_r_peaks(filtered, fs, **config["peak_detection"])
    plotter.plot_r_peaks(time, filtered, peaks)
    logger.info("Detected R-peaks: %d", len(peaks))
    if len(peaks) >= 2:
        rr = calculate_rr_intervals(peaks, fs)
        rates = calculate_heart_rate(rr)
        plotter.plot_signal(time[peaks[1:]], rates, "ecg_instantaneous_heart_rate",
                            "Instantaneous Heart Rate", ylabel="Heart Rate [BPM]", marker="o")
        logger.info("RR [s]: %s | HR [BPM]: %s", rr, rates)
        logger.info("Mean RR %.4f s | Mean instantaneous HR %.2f BPM | HR from mean RR %.2f BPM",
                    rr.mean(), rates.mean(), 60 / rr.mean())
    else:
        logger.warning("Fewer than two peaks. Skipping heart rate.")

    reference = load_reference_beats(config["record"])
    reference = reference[reference < len(raw)]
    if not len(reference) or not len(peaks):
        logger.warning("Validation skipped. Reference or detection array is empty.")
        return report
    tp, fp, fn, errors, false_peaks = evaluate_detection(
        peaks, reference, fs, tolerance_ms=config["validation"]["tolerance_ms"])
    sensitivity, ppv = calculate_metrics(tp, fp, fn)
    logger.info("TP %d | FP %d | FN %d | sensitivity %.3f%% | PPV %.3f%%",
                tp, fp, fn, 100 * sensitivity, 100 * ppv)
    if len(errors):
        absolute = np.abs(errors)
        logger.info("Mean/max absolute timing error %.3f/%.3f samples (%.3f/%.3f ms)",
                    absolute.mean(), absolute.max(), absolute.mean()*1000/fs, absolute.max()*1000/fs)
    if fp:
        logger.info("False positives [samples]: %s | [s]: %s", false_peaks, false_peaks / fs)
        plotter.plot_false_positive(time, filtered, peaks, reference, false_peaks[0], fs)
    return report


def main() -> None:

    config_path = ROOT / "config.json"

    # Load configuration and initialize logger
    try:
        config = json.loads(
            config_path.read_text(encoding="utf-8-sig")
        )

        # Initialize logger with duration prefix
        setup_logger(config["duration"])

    except (OSError, KeyError, TypeError, ValueError):
        setup_logger()
        logger.exception("Could not load configuration: %s", config_path)
        raise

    logger.info("Configuration file: %s", config_path)

    # Start ECG analysis
    try:
        logger.info(
            "Record: %s | Duration: %s s",
            config["record"],
            config["duration"]
        )

        report = run(config)

    except (OSError, KeyError, TypeError, ValueError, RuntimeError):
        logger.exception("ECG analysis failed")
        raise

    logger.info("Report saved to %s", report)


if __name__ == "__main__":
    main()

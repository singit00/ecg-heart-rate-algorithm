"""Regression tests for ECG algorithm boundary conditions."""

import numpy as np
import pytest

from src.heart_rate import calculate_heart_rate, calculate_rr_intervals
from src.peak_detection import detect_r_peaks
from src.validation import evaluate_detection


@pytest.mark.parametrize(
    "r_peaks",
    [
        [],
        [360],
    ],
    ids=["no-peaks", "single-peak"],
)
def test_heart_rate_with_insufficient_peaks(r_peaks):
    # Arrange
    fs = 360
    peaks = np.array(r_peaks, dtype=int)

    # Act
    rr_intervals = calculate_rr_intervals(peaks, fs)
    heart_rate = calculate_heart_rate(rr_intervals)

    # Assert
    assert rr_intervals.size == 0
    assert heart_rate.size == 0


def test_no_r_peaks_in_flat_signal():
    # Arrange
    fs = 360
    signal = np.zeros(3600)

    # Act
    peaks = detect_r_peaks(signal, fs)

    # Assert
    assert peaks.size == 0


def test_detection_at_tolerance_boundary():
    # Arrange
    fs = 1000
    reference_peaks = np.array([1000, 2000, 3000])
    detected_peaks = np.array([950, 2050, 3051])

    # Act
    tp, fp, fn, timing_errors, false_positive_peaks = (
        evaluate_detection(
            detected_peaks,
            reference_peaks,
            fs,
            tolerance_ms=50,
        )
    )

    # Assert
    assert tp == 2
    assert fp == 1
    assert fn == 1

    np.testing.assert_array_equal(
        timing_errors, [-50, 50]
    )

    np.testing.assert_array_equal(
        false_positive_peaks, [3051]
    )


def test_duplicate_detection_is_false_positive():
    # Arrange
    fs = 1000
    reference_peaks = np.array([1000, 2000])
    detected_peaks = np.array([1000, 1005])

    # Act
    tp, fp, fn, timing_errors, false_positive_peaks = (
        evaluate_detection(
            detected_peaks,
            reference_peaks,
            fs,
            tolerance_ms=50,
        )
    )

    # Assert
    assert tp == 1
    assert fp == 1
    assert fn == 1

    np.testing.assert_array_equal(timing_errors, [0])

    np.testing.assert_array_equal(
        false_positive_peaks, [1005]
    )
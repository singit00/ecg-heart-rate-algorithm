import numpy as np

from src.preprocessing import remove_mean


def test_remove_mean_removes_dc_offset():
    # Arrange
    ecg = np.array([2.0, 4.0, 6.0])
    expected = np.array([-2.0, 0.0, 2.0])

    # Act
    result = remove_mean(ecg)

    # Assert
    np.testing.assert_allclose(result, expected)
    np.testing.assert_allclose(np.mean(result), 0.0)
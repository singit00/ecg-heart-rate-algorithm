import logging
from pathlib import Path
from matplotlib.figure import Figure


logger = logging.getLogger(__name__)


class Plot:

    def __init__(self, config, root=None):
        """Initialize plot configuration and output directory."""

        # Define project root directory
        root = (
            Path(root)
            if root is not None
            else Path(__file__).resolve().parents[1]
        )

        # Read configuration
        self.record = str(config["record"])
        self.duration = config["duration"]

        self.extension = "." + config["plots_extension"].lstrip(".")

        # Validate duration
        if self.duration < 0:
            raise ValueError("Duration must be zero or positive")

        # Define duration folder
        if self.duration == 0:
            folder_name = "full"
        else:
            folder_name = f"{self.duration}_s"

        # Define output directory
        self.directory = (
            root
            / config["plots_directory"]
            / self.record
            / folder_name
        )

        # Create directory if it does not exist
        self.directory.mkdir(parents=True, exist_ok=True)

        logger.info("Plot directory: %s", self.directory)

    # ============================================================
    # SAVE PLOT
    # ============================================================

    def _save(
        self,
        ax,
        name,
        title,
        xlabel="Time [s]",
        ylabel="Amplitude [mV]"
    ):
        """Save figure to the configured output directory."""

        if not name or Path(name).name != name:
            raise ValueError("Pass a filename without a directory")

        if not name.lower().endswith(self.extension.lower()):
            name += self.extension

        path = self.directory / name

        ax.set_title(title)
        ax.set_xlabel(xlabel)
        ax.set_ylabel(ylabel)

        ax.grid(True, alpha=0.25)

        # Display legend only if labels are available
        if ax.get_legend_handles_labels()[1]:
            ax.legend()

        try:
            ax.figure.savefig(
                path,
                dpi=150,
                bbox_inches="tight"
            )

            logger.info("Plot saved as: %s", path)

        except (OSError, ValueError, RuntimeError):
            logger.exception("Could not save plot: %s", path)
            raise

        return path

    # ============================================================
    # PLOT SINGLE SIGNAL
    # ============================================================

    def plot_signal(
        self,
        x,
        y,
        name,
        title,
        xlabel="Time [s]",
        ylabel="Amplitude [mV]",
        **style
    ):
        """Plot a single signal."""

        ax = Figure(figsize=(12, 4)).subplots()

        ax.plot(x, y, **style)

        return self._save(
            ax,
            name,
            title,
            xlabel,
            ylabel
        )

    # ============================================================
    # PLOT RAW VS FILTERED ECG
    # ============================================================

    def plot_filtered_ecg(self, time, raw, filtered):
        """Compare raw and filtered ECG signals."""

        ax = Figure(figsize=(12, 5)).subplots()

        ax.plot(
            time,
            raw,
            label="Raw ECG",
            alpha=0.6
        )

        ax.plot(
            time,
            filtered,
            label="Filtered ECG"
        )

        return self._save(
            ax,
            "ecg_raw_vs_filtered_ecg",
            "Raw vs. Filtered ECG"
        )

    # ============================================================
    # PLOT R-PEAK DETECTION
    # ============================================================

    def plot_r_peaks(self, time, filtered, peaks):
        """Plot filtered ECG and detected R-peaks."""

        ax = Figure(figsize=(12, 5)).subplots()

        ax.plot(
            time,
            filtered,
            label="Filtered ECG"
        )

        ax.plot(
            time[peaks],
            filtered[peaks],
            "rx",
            label="Detected R-peaks"
        )

        return self._save(
            ax,
            "ecg_r_peaks_detected",
            "ECG R-Peak Detection"
        )

    # ============================================================
    # PLOT FALSE POSITIVE ANALYSIS
    # ============================================================

    def plot_false_positive(
        self,
        time,
        filtered,
        peaks,
        reference,
        fp,
        fs
    ):
        """Analyze a false-positive detection."""

        # Define analysis window of +/- 2 seconds
        start = max(0, fp - int(2 * fs))
        end = min(len(time), fp + int(2 * fs))

        ax = Figure(figsize=(12, 5)).subplots()

        # Plot filtered ECG
        ax.plot(
            time[start:end],
            filtered[start:end],
            label="Filtered ECG"
        )

        # Select detected peaks
        local_peaks = peaks[
            (peaks >= start) & (peaks < end)
        ]

        # Select reference peaks
        local_reference = reference[
            (reference >= start) & (reference < end)
        ]

        # Plot detected peaks
        ax.plot(
            time[local_peaks],
            filtered[local_peaks],
            "rx",
            label="Detected R-Peaks"
        )

        # Plot reference peaks
        ax.plot(
            time[local_reference],
            filtered[local_reference],
            "go",
            fillstyle="none",
            label="Reference Beats"
        )

        # Highlight false positive
        ax.plot(
            time[fp],
            filtered[fp],
            "kx",
            markersize=14,
            label="False Positive"
        )

        return self._save(
            ax,
            "false_positive_analysis",
            f"False Positive Analysis at {time[fp]:.2f} s"
        )
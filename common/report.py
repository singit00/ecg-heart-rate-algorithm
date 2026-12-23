import numpy as np


def save_ecg_statistics(ecg, fs, config_output_file):
    with open(config_output_file, "w", encoding="utf-8") as file:

        print("========== ECG STATISTICS ==========", file=file)
        print(f"Sampling frequency: {fs} Hz", file=file)
        print(f"Number of samples: {len(ecg)}", file=file)
        print(f"Duration: {len(ecg) / fs:.2f} seconds", file=file)
        print(file=file)

        print(f"Minimum: {np.min(ecg):.4f}", file=file)
        print(f"Maximum: {np.max(ecg):.4f}", file=file)
        print(f"Mean: {np.mean(ecg):.4f}", file=file)
        print(f"Standard deviation: {np.std(ecg):.4f}", file=file)
        print("====================================", file=file)
        

def append_filter_configuration(output_file, config):

    filter_config = config["filter"]

    with open(output_file, "a", encoding="utf-8") as file:

        print("\n========== FILTER CONFIGURATION ==========", file=file)
        print(f"Lowcut frequency: {filter_config['lowcut_hz']} Hz", file=file)
        print(f"Highcut frequency: {filter_config['highcut_hz']} Hz", file=file)
        print(f"Filter order: {filter_config['order']}", file=file)
        print("=" * 42, file=file)

